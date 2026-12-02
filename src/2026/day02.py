from itertools import product
from pathlib import Path

f = open(Path(__file__).parent / ".input/day02")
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
for c, n in zip(program[:-1], program[1:]):
    part_1 += paths[c + n]

print(part_1)


program = "rybryb"

for wp in waypoint_path:
    print(program.count(wp))
