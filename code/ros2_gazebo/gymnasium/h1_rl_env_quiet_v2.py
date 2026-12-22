import math
import subprocess
import time

import gymnasium as gym
import numpy as np
import rclpy

from gymnasium import spaces
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import JointState, Imu
from std_msgs.msg import Float64


# ------------------------------------------------------------
# H1 강화학습 환경
# 첫 목표: 걷기 전에 "넘어지지 않고 서 있기"
# ------------------------------------------------------------

CONTROL_JOINTS = [
    "left_hip_yaw_joint",
    "left_hip_pitch_joint",
    "left_hip_roll_joint",
    "left_knee_joint",
    "left_ankle_pitch_joint",
    "left_ankle_roll_joint",

    "right_hip_yaw_joint",
    "right_hip_pitch_joint",
    "right_hip_roll_joint",
    "right_knee_joint",
    "right_ankle_pitch_joint",
    "right_ankle_roll_joint",

    "torso_joint",
]

JOINT_COUNT = len(CONTROL_JOINTS)

# 처음에는 작은 범위만 움직이게 제한
ACTION_SCALE = 0.20

# 제어 주기 약 20 Hz
STEP_TIME = 0.05

# 한 에피소드 최대 길이
MAX_EPISODE_STEPS = 1000

# 넘어졌다고 판단할 각도
FALL_ANGLE = math.radians(45.0)


def quaternion_to_roll_pitch(x, y, z, w):
    # Roll
    sinr_cosp = 2.0 * (w * x + y * z)
    cosr_cosp = 1.0 - 2.0 * (x * x + y * y)
    roll = math.atan2(sinr_cosp, cosr_cosp)

    # Pitch
    sinp = 2.0 * (w * y - z * x)

    if abs(sinp) >= 1.0:
        pitch = math.copysign(math.pi / 2.0, sinp)
    else:
        pitch = math.asin(sinp)

    return roll, pitch


class H1RosNode(Node):
    def __init__(self):
        super().__init__("h1_rl_env")

        self.joint_positions = np.zeros(JOINT_COUNT, dtype=np.float32)
        self.joint_velocities = np.zeros(JOINT_COUNT, dtype=np.float32)

        self.roll = 0.0
        self.pitch = 0.0

        self.angular_velocity = np.zeros(3, dtype=np.float32)

        self.joint_ready = False
        self.imu_ready = False

        # ----------------------------------------------------
        # Subscribers
        # ----------------------------------------------------

        self.create_subscription(
            JointState,
            "/joint_states",
            self.joint_state_callback,
            qos_profile_sensor_data,
        )

        self.create_subscription(
            Imu,
            "/imu",
            self.imu_callback,
            qos_profile_sensor_data,
        )

        # ----------------------------------------------------
        # Joint command publishers
        # /h1/<joint_name>/cmd_pos
        # ----------------------------------------------------

        self.command_publishers = {}

        for joint in CONTROL_JOINTS:
            topic = f"/h1/{joint}/cmd_pos"

            self.command_publishers[joint] = self.create_publisher(
                Float64,
                topic,
                10,
            )

    def joint_state_callback(self, msg):
        name_to_index = {
            name: i for i, name in enumerate(msg.name)
        }

        for i, joint in enumerate(CONTROL_JOINTS):
            if joint not in name_to_index:
                continue

            source_index = name_to_index[joint]

            if source_index < len(msg.position):
                self.joint_positions[i] = msg.position[source_index]

            if source_index < len(msg.velocity):
                self.joint_velocities[i] = msg.velocity[source_index]

        self.joint_ready = True

    def imu_callback(self, msg):
        q = msg.orientation

        self.roll, self.pitch = quaternion_to_roll_pitch(
            q.x,
            q.y,
            q.z,
            q.w,
        )

        self.angular_velocity[:] = [
            msg.angular_velocity.x,
            msg.angular_velocity.y,
            msg.angular_velocity.z,
        ]

        self.imu_ready = True

    def send_joint_targets(self, targets):
        for joint, value in zip(CONTROL_JOINTS, targets):
            msg = Float64()
            msg.data = float(value)

            self.command_publishers[joint].publish(msg)


class H1Env(gym.Env):
    metadata = {
        "render_modes": []
    }

    def __init__(self):
        super().__init__()

        if not rclpy.ok():
            rclpy.init()

        self.node = H1RosNode()

        self.step_count = 0

        # 직전 Action 저장
        # 현재 Action이 이전 Step보다 얼마나 급격하게 바뀌었는지
        # 계산하여 불필요한 좌우 반복 동작을 억제하는 데 사용
        self.previous_action = np.zeros(
            JOINT_COUNT,
            dtype=np.float32,
        )

        self.last_reward_terms = {}

        # ----------------------------------------------------
        # Action
        #
        # PPO 출력:
        # -1 ~ +1
        #
        # 실제 관절 명령:
        # -0.2 ~ +0.2 rad
        # ----------------------------------------------------

        self.action_space = spaces.Box(
            low=-1.0,
            high=1.0,
            shape=(JOINT_COUNT,),
            dtype=np.float32,
        )

        # ----------------------------------------------------
        # Observation
        #
        # joint position : 13
        # joint velocity : 13
        # roll, pitch    : 2
        # IMU angular    : 3
        #
        # 총 31개
        # ----------------------------------------------------

        observation_size = (
            JOINT_COUNT
            + JOINT_COUNT
            + 2
            + 3
        )

        self.observation_space = spaces.Box(
            low=-np.inf,
            high=np.inf,
            shape=(observation_size,),
            dtype=np.float32,
        )

        print()
        print("======================================")
        print(" H1 Gymnasium Environment")
        print("======================================")
        print(f"Control joints : {JOINT_COUNT}")
        print(f"Observation    : {observation_size}")
        print(f"Action scale   : ±{ACTION_SCALE} rad")
        print("======================================")
        print()

        self._wait_for_initial_state()

    # --------------------------------------------------------
    # ROS 메시지 기다리기
    # --------------------------------------------------------

    def _wait_for_initial_state(self, timeout=10.0):
        start = time.monotonic()

        while time.monotonic() - start < timeout:
            rclpy.spin_once(
                self.node,
                timeout_sec=0.05,
            )

            if self.node.joint_ready and self.node.imu_ready:
                print("ROS state received: OK")
                return

        raise RuntimeError(
            "ROS state timeout: /joint_states 또는 /imu를 받지 못했습니다."
        )

    # --------------------------------------------------------
    # Observation 생성
    # --------------------------------------------------------

    def _get_observation(self):
        obs = np.concatenate([
            self.node.joint_positions,
            self.node.joint_velocities,

            np.array(
                [
                    self.node.roll,
                    self.node.pitch,
                ],
                dtype=np.float32,
            ),

            self.node.angular_velocity,
        ])

        return obs.astype(np.float32)

    # --------------------------------------------------------
    # Reward
    # --------------------------------------------------------

    def _calculate_reward(self, action):
        roll = self.node.roll
        pitch = self.node.pitch

        # ----------------------------------------------------
        # 1. 직립 자세 보상
        # 몸이 수직일수록 1에 가까움
        # ----------------------------------------------------
        upright_reward = (
            math.cos(roll)
            * math.cos(pitch)
        )

        # 살아 있는 것 자체에 작은 보상
        alive_reward = 0.5

        # ----------------------------------------------------
        # 2. 몸체 회전 억제
        # IMU 각속도가 클수록 패널티
        # ----------------------------------------------------
        angular_penalty = (
            0.05
            * float(
                np.sum(
                    np.square(
                        self.node.angular_velocity
                    )
                )
            )
        )

        # ----------------------------------------------------
        # 3. 기본 자세에서 과도하게 벗어나는 것 억제
        # ----------------------------------------------------
        joint_position_penalty = (
            0.02
            * float(
                np.mean(
                    np.square(
                        self.node.joint_positions
                    )
                )
            )
        )

        # ----------------------------------------------------
        # 4. 관절 와리가리 억제
        # Observation에 이미 들어오는 관절 속도를 Reward에도 사용
        # 관절이 계속 빠르게 움직일수록 패널티 증가
        # ----------------------------------------------------
        joint_velocity_penalty = (
            0.03
            * float(
                np.mean(
                    np.square(
                        self.node.joint_velocities
                    )
                )
            )
        )

        # ----------------------------------------------------
        # 5. 큰 Action 억제
        # 필요 이상의 큰 관절 명령을 방지
        # ----------------------------------------------------
        action_magnitude_penalty = (
            0.01
            * float(
                np.mean(
                    np.square(action)
                )
            )
        )

        # ----------------------------------------------------
        # 6. Action 급변 억제
        # +값과 -값을 빠르게 오가는 동작에 직접 패널티
        # ----------------------------------------------------
        action_delta = action - self.previous_action

        action_change_penalty = (
            0.05
            * float(
                np.mean(
                    np.square(action_delta)
                )
            )
        )

        reward = (
            1.5 * upright_reward
            + alive_reward
            - angular_penalty
            - joint_position_penalty
            - joint_velocity_penalty
            - action_magnitude_penalty
            - action_change_penalty
        )

        # 학습 중 Reward 구성 확인용
        self.last_reward_terms = {
            "upright_reward": float(upright_reward),
            "alive_reward": float(alive_reward),
            "angular_penalty": float(angular_penalty),
            "joint_position_penalty": float(joint_position_penalty),
            "joint_velocity_penalty": float(joint_velocity_penalty),
            "action_magnitude_penalty": float(action_magnitude_penalty),
            "action_change_penalty": float(action_change_penalty),
            "action_change_rms": float(
                np.sqrt(
                    np.mean(
                        np.square(action_delta)
                    )
                )
            ),
        }

        return float(reward)

    # --------------------------------------------------------
    # Fall detection
    # --------------------------------------------------------

    def _has_fallen(self):
        if abs(self.node.roll) > FALL_ANGLE:
            return True

        if abs(self.node.pitch) > FALL_ANGLE:
            return True

        return False

    # --------------------------------------------------------
    # Gazebo reset
    # --------------------------------------------------------

    def _reset_gazebo(self):
        command = [
            "gz",
            "service",
            "-s",
            "/world/demo/control",
            "--reqtype",
            "gz.msgs.WorldControl",
            "--reptype",
            "gz.msgs.Boolean",
            "--timeout",
            "3000",
            "--req",
            "reset: {all: true}",
        ]

        result = subprocess.run(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=5,
        )

        if result.returncode != 0:
            raise RuntimeError(
                "Gazebo reset 실패:\n"
                + result.stderr
            )

    # --------------------------------------------------------
    # Gymnasium reset()
    # --------------------------------------------------------

    def reset(self, *, seed=None, options=None):
        super().reset(seed=seed)

        self.step_count = 0

        # Episode 시작 시 이전 Action 초기화
        self.previous_action.fill(0.0)
        self.last_reward_terms = {}

        self.node.joint_ready = False
        self.node.imu_ready = False

        self._reset_gazebo()

        # reset 직후 Gazebo가 안정화될 약간의 시간
        start = time.monotonic()

        while time.monotonic() - start < 0.5:
            rclpy.spin_once(
                self.node,
                timeout_sec=0.02,
            )

        # 기본 자세 명령
        zero_targets = np.zeros(
            JOINT_COUNT,
            dtype=np.float32,
        )

        self.node.send_joint_targets(
            zero_targets
        )

        self._wait_for_initial_state()

        observation = self._get_observation()

        info = {
            "roll": self.node.roll,
            "pitch": self.node.pitch,
        }

        return observation, info

    # --------------------------------------------------------
    # Gymnasium step()
    # --------------------------------------------------------

    def step(self, action):
        action = np.asarray(
            action,
            dtype=np.float32,
        )

        action = np.clip(
            action,
            -1.0,
            1.0,
        )

        # PPO action → 실제 관절 rad
        targets = action * ACTION_SCALE

        self.node.send_joint_targets(
            targets
        )

        # wall-clock 기준으로 제어 주기 유지
        start = time.monotonic()

        while time.monotonic() - start < STEP_TIME:
            rclpy.spin_once(
                self.node,
                timeout_sec=0.005,
            )

        self.step_count += 1

        observation = self._get_observation()

        reward = self._calculate_reward(
            action
        )

        # 다음 Step의 Action 변화량 계산을 위해 저장
        self.previous_action = action.copy()

        terminated = self._has_fallen()

        truncated = (
            self.step_count
            >= MAX_EPISODE_STEPS
        )

        if terminated:
            # 기존 -5보다 크게 주어 넘어짐을 명확히 불리하게 평가
            reward -= 20.0

        info = {
            "roll": self.node.roll,
            "pitch": self.node.pitch,
            "step": self.step_count,
            "joint_speed_rms": float(
                np.sqrt(
                    np.mean(
                        np.square(
                            self.node.joint_velocities
                        )
                    )
                )
            ),
            "action_change_rms": self.last_reward_terms.get(
                "action_change_rms",
                0.0,
            ),
            "reward_terms": dict(self.last_reward_terms),
        }

        return (
            observation,
            reward,
            terminated,
            truncated,
            info,
        )

    def close(self):
        self.node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    env = H1Env()

    print()
    print("Environment creation: OK")
    print("Observation shape:", env.observation_space.shape)
    print("Action shape:", env.action_space.shape)

    obs, info = env.reset()

    print()
    print("Reset: OK")
    print("Observation:", obs)
    print("Roll :", info["roll"])
    print("Pitch:", info["pitch"])

    env.close()
