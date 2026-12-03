from itertools import product
from pathlib import Path

f = open(Path(__file__).parent / ".input/day02_max")  # pyright: ignore[reportCallIssue]
data = f.read().strip()
f.close()

waypoint_path = "roygbv"
waypoint_path_length = len(waypoint_path)
program = data
paths = {}
for waypoint_current, waypoint_next in product(waypoint_path, repeat=2):
    p_c = waypoint_path.index(waypoint_current)
    p_n = waypoint_path.index(waypoint_next)
    paths[waypoint_current + waypoint_next] = (
        p_n - p_c if p_n > p_c else p_n + waypoint_path_length - p_c
    )

program = "r" + program

part_1 = 0
for c, n in zip(program[:-1], program[1:]):  # pyright: ignore[reportCallIssue]
    part_1 += paths[c + n]

print(part_1)  # pyright: ignore[reportCallIssue]

available_waypoints = ""
for x in waypoint_path:
    if x in program:
        available_waypoints += x
available_waypoints = available_waypoints[1:]

part_2 = 0
c = "r"
while available_waypoints:
    n = available_waypoints[-1]
    part_2 += paths[c + n]

    c = n
    available_waypoints = available_waypoints[:-1]

for wp in waypoint_path:
    part_2 += waypoint_path_length * (
        program.count(wp) - 1 if program.count(wp) > 0 else 0
    )

print(part_2)  # pyright: ignore[reportCallIssue]
