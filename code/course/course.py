"""Clockwise course geometry and path commands, in metres and radians."""

from dataclasses import dataclass
from math import atan2, cos, hypot, pi, radians, sin, tan
from xml.etree.ElementTree import Element, SubElement, indent, tostring

VARIANTS = {
    "course_easy": (8, 0.05),
    "course_main": (12, 0.05),
    "course_challenge": (12, 0.10),
}
SIDE = 13.0
PERIMETER = 4 * SIDE
ORIGINS = ((0, SIDE), (SIDE, SIDE), (SIDE, 0), (0, 0))
DIRECTIONS = ((1, 0), (0, -1), (-1, 0), (0, 1))
START_PROGRESS = 3.5 * SIDE


@dataclass(frozen=True)
class Segment:
    start: float
    end: float
    name: str
    z0: float = 0
    z1: float = 0


def segments(side, variant):
    angle, step = VARIANTS[variant]
    if side == 0:
        peak = 3 * tan(radians(angle))
        return (
            Segment(1, 3, "flat"),
            Segment(3, 6, "slope_up", 0, peak),
            Segment(6, 7, "flat", peak, peak),
            Segment(7, 10, "slope_down", peak, 0),
            Segment(10, 12, "flat"),
        )
    if side == 2:
        up = tuple(
            Segment(3 + i * 0.3, 3 + (i + 1) * 0.3, "stairs_up",
                    (i + 1) * step, (i + 1) * step)
            for i in range(6)
        )
        down = tuple(
            Segment(5.8 + i * 0.3, 5.8 + (i + 1) * 0.3, "stairs_down",
                    (5 - i) * step, (5 - i) * step)
            for i in range(6)
        )
        return (Segment(1, 3, "flat"), *up,
                Segment(4.8, 5.8, "flat", 6 * step, 6 * step), *down,
                Segment(7.6, 9.6, "flat"), Segment(9.6, 12, "flat"))
    return (Segment(1, 12, "flat"),)


def local_coordinates(x, y, side):
    ox, oy = ORIGINS[side]
    dx, dy = DIRECTIONS[side]
    return (x - ox) * dx + (y - oy) * dy, (y - oy) * dx - (x - ox) * dy


def world_coordinates(side, along, across=0):
    ox, oy = ORIGINS[side]
    dx, dy = DIRECTIONS[side]
    return ox + along * dx - across * dy, oy + along * dy + across * dx


def course_terrain_label(x, y, variant="course_main"):
    """Return (label, signed slope degrees, step height in metres)."""
    angle, step = VARIANTS[variant]
    if any(abs(x - ox) <= 1 and abs(y - oy) <= 1 for ox, oy in ORIGINS):
        return "corner", 0, 0
    for side in range(4):
        along, across = local_coordinates(x, y, side)
        if abs(across) <= 1:
            for segment in segments(side, variant):
                if segment.start <= along < segment.end:
                    name = segment.name
                    slope = {"slope_up": angle, "slope_down": -angle}.get(name, 0)
                    return name, slope, step if name.startswith("stairs") else 0
    return "off_course", 0, 0


def project(x, y, previous_progress=None):
    """Return centreline progress and lateral distance; unwrap using prior progress."""
    candidates = []
    for side in range(4):
        along, across = local_coordinates(x, y, side)
        clipped = max(0.0, min(SIDE, along))
        progress = (side * SIDE + clipped) % PERIMETER
        if previous_progress is not None:
            progress += PERIMETER * round((previous_progress - progress) / PERIMETER)
        distance = hypot(along - clipped, across)
        continuity = abs(progress - previous_progress) if previous_progress is not None else 0
        candidates.append((distance, continuity, progress))
    distance, _, progress = min(candidates)
    return progress, distance


def command(x, y, yaw, previous_progress=None):
    """Return ((forward m/s, lateral m/s, yaw rad/s), progress, deviation)."""
    progress, deviation = project(x, y, previous_progress)
    target = (progress + 1.0) % PERIMETER
    side = int(target // SIDE)
    tx, ty = world_coordinates(side, target % SIDE)
    error = atan2(ty - y, tx - x) - yaw
    error = atan2(sin(error), cos(error))
    along = progress % SIDE
    speed = 0.3 if along >= SIDE - 1 or along <= 1 else 0.5
    distance = max(hypot(tx - x, ty - y), 1e-6)
    turn = 2 * speed * sin(error) / distance
    if abs(error) > pi / 2:
        turn = 2 * error
    return (speed, 0.0, max(-1.0, min(1.0, turn))), progress, deviation


def course_xml(variant):
    """Build standalone MJCF suitable for attachment to an evaluator scene."""
    root = Element("mujoco", model=variant)
    assets = SubElement(root, "asset")
    world = SubElement(root, "worldbody")

    def mesh(name, side, start, end, low, high, left, right, color, marker=False):
        attributes = {"contype": "0", "conaffinity": "0"} if marker else {}
        bottom = min(low, high) - (0.001 if marker else 0.12)
        vertices = [
            (*world_coordinates(side, along, across), z)
            for along, across, z in (
                (start, left, bottom), (end, left, bottom),
                (end, right, bottom), (start, right, bottom),
                (start, left, low), (end, left, high),
                (end, right, high), (start, right, low),
            )
        ]
        SubElement(assets, "mesh", name=name,
                   vertex=" ".join(str(value) for vertex in vertices for value in vertex),
                   face="0 2 1 0 3 2 4 5 6 4 6 7 0 1 5 0 5 4 1 2 6 1 6 5 2 3 7 2 7 6 3 0 4 3 4 7")
        SubElement(world, "geom", name=name, type="mesh", mesh=name, rgba=color, **attributes)

    for side in range(4):
        mesh(f"corner_{side}", side, -1, 1, 0, 0, -1, 1, ".43 .43 .43 1")
        mesh(f"corner_line_{side}", side, 0, 1, .003, .003, -.02, .02, "1 .85 .1 1", True)
        previous_side = (side - 1) % 4
        mesh(f"corner_in_{side}", previous_side, SIDE - 1, SIDE, .003, .003,
             -.02, .02, "1 .85 .1 1", True)
        last_name = None
        for index, segment in enumerate(segments(side, variant)):
            a, b, name, z0, z1 = segment.start, segment.end, segment.name, segment.z0, segment.z1
            tag = f"{side}_{index}"
            mesh(f"floor_{tag}", side, a, b, z0, z1, -1, 1, ".38 .40 .43 1")
            mesh(f"line_{tag}", side, a, b, z0 + .003, z1 + .003,
                 -.02, .02, "1 .85 .1 1", True)
            if name != last_name:
                mark_end = a + .035
                mark_z = z0 + (z1 - z0) * .035 / (b - a)
                mesh(f"boundary_{tag}", side, a, mark_end, z0 + .005, mark_z + .005,
                     -1, 1, ".1 .75 1 1", True)
            last_name = name
    indent(root)
    return tostring(root, encoding="unicode") + "\n"


if __name__ == "__main__":
    from pathlib import Path

    for course in VARIANTS:
        Path(f"{course}.xml").write_text(course_xml(course), encoding="utf-8")
