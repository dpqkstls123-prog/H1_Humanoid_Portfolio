"""H1 rough-terrain variants used by the migration worker."""

def configure(cfg, variant, num_envs, target):
    cfg.env.scene.num_envs = num_envs
    cfg.agent.max_iterations = target
    if variant == "progress":
        from mjlab.managers.reward_manager import RewardTermCfg
        from progress_reward import forward_progress

        command = cfg.env.rewards["track_linear_velocity"].params["command_name"]
        cfg.env.rewards["forward_progress"] = RewardTermCfg(
            func=forward_progress, weight=0.5, params={"command_name": command}
        )
    return cfg
