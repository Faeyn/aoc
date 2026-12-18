import re
from collections import defaultdict
from pathlib import Path

with open(Path(__file__).parent / ".input/day07") as f:
    data = f.read().splitlines()
rel = defaultdict(list)  # node -> list of (other, dx, dy): other = node + (dx, dy)
duos = []  # (mid, a, b): mid = (a + b) / 2
pos = {}

for line in data:
    if m := re.match(r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)", line):
        node, x, y, ref = m.groups()
        x, y = int(x), int(y)
        rel[ref].append((node, x, y))  # node = ref + (x, y)
        rel[node].append((ref, -x, -y))  # ref  = node - (x, y)
    elif m := re.match(r"(\w+) is between (\w+) and (\w+)", line):
        duos.append(m.groups())
    elif m := re.match(r"(\w+) is at ([+-]?\d+),([+-]?\d+)", line):
        node, x, y = m.groups()
        pos[node] = (int(x), int(y))

changed = True
while changed:
    changed = False
    for node in list(pos):
        px, py = pos[node]
        for other, dx, dy in rel[node]:
            if other not in pos:
                pos[other] = (px + dx, py + dy)
                changed = True
    for mid, a, b in duos:
        known = {n for n in (mid, a, b) if n in pos}
        if len(known) != 2:
            continue
        if mid not in pos:
            (ax, ay), (bx, by) = pos[a], pos[b]
            assert (ax + bx) % 2 == 0 and (ay + by) % 2 == 0
            pos[mid] = ((ax + bx) // 2, (ay + by) // 2)
        else:
            known_end = a if a in pos else b
            missing = b if known_end == a else a
            (mx, my), (kx, ky) = pos[mid], pos[known_end]
            pos[missing] = (2 * mx - kx, 2 * my - ky)
        changed = True

print(pos.get("SHOVEL"))
print(pos.get("X"))
