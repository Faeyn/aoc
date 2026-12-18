import re
from collections import defaultdict
from itertools import combinations, product
from pathlib import Path

import numpy as np

with open(Path(__file__).parent / ".input/day07") as f:
    data = f.read().splitlines()

solo, duo, pos = {}, {}, {}
d = {}

for i, line in enumerate(data):
    m = re.match(r"(\w+) is ([+-]?\d+),([+-]\d+) from (\w+)", line)
    if m:
        node, x, y, ref = m.groups()
        solo[node] = (i, int(x), int(y), ref)
        d[node] = ref, int(x), int(y)
        d[ref] = node, -int(x), -int(y)

    m = re.match(r"(\w+) is between (\w+) and (\w+)", line)
    if m:
        node, ref1, ref2 = m.groups()
        duo[node] = (i, ref1, ref2)
        d[tuple(sorted([ref1, ref2]))] = node, "mid", ref1, ref2
        d[tuple(sorted([node, ref2]))] = ref1, "ext", node, ref2
        d[tuple(sorted([ref1, node]))] = ref2, "ext", node, ref1

    m = re.match(r"(\w+) is at (\d+),(\d+)", line)
    if m:
        node, x, y = m.groups()
        pos[node] = (int(x), int(y))

# q = ["SHOVEL"]
# nodes = set()
# conditions = {}
# while q:
#     node = q.pop()
#     nodes.add(node)

#     if node in solo:
#         id, x, y, ref = solo[node]
#         conditions[id] = ("solo", node, ref, x, y)
#         if ref not in nodes:
#             q.append(ref)

#     if node in duo:
#         id, ref1, ref2 = duo[node]
#         conditions[id] = ("duo", node, ref1, ref2)
#         for n in [ref1, ref2]:
#             if n not in nodes:
#                 q.append(n)

#     if node in pos:
#         x, y = pos[node]
#         conditions[id] = ("pos", node, x, y)

# nm = {n: i for i, n in enumerate(nodes)}

# A = np.zeros((len(nodes), len(conditions)))
# bx = np.zeros(len(nodes))
# by = np.zeros(len(nodes))

# for r, con in enumerate(conditions.values()):
#     if con[0] == "solo":
#         id, node, ref, x, y = con
#         A[r][nm[node]] = 1
#         A[r][nm[ref]] = -1
#         bx[r] = x
#         by[r] = y

#     if con[0] == "duo":
#         id, node, ref1, ref2 = con
#         A[r][nm[node]] = 1
#         A[r][nm[ref1]] = -0.5
#         A[r][nm[ref2]] = -0.5

#     if con[0] == "pos":
#         id, node, x, y = con
#         A[r][nm[node]] = 1
#         bx[r] = x
#         by[r] = y

# x = np.linalg.solve(A, bx)  # Solve for x
# y = np.linalg.solve(A, by)
# print(int(x[nm["SHOVEL"]]), int(y[nm["SHOVEL"]]))

length_prev = 0

while length_prev != len(pos):
    length_prev = len(pos)
    print(len(pos))

    new_pos = {}
    for node in pos:
        if node in d:
            ref, x, y = d[node]
            if ref in pos:
                continue
            new_pos[ref] = (x + pos[node][0], y + pos[node][1])

    for r1, r2 in product(pos, repeat=2):
        if tuple(sorted([r1, r2])) in d:
            ref, id, ref1, ref2 = d[tuple(sorted([r1, r2]))]
            if ref in pos:
                continue
            p1 = pos[ref1]
            p2 = pos[ref2]
            if id == "mid":
                new_pos[ref] = (int((p1[0] + p2[0]) / 2), int((p1[1] + p2[1]) / 2))
            if id == "ext":
                new_pos[ref] = (int(p1[0] * 2 - p2[0]), int(p1[1] * 2 - p2[1]))

    pos.update(new_pos)

print(pos)
print("X" in pos, "SHOVEL" in pos)
