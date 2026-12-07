import re
from pathlib import Path

import numpy as np

with open(Path(__file__).parent / ".input/day07") as f:
    data = f.read().splitlines()

solo, duo, pos = {}, {}, {}

for line in data:
    m = re.match(r"(\w+) is ([+-]?\d+),([+-]\d+) from (\w+)", line)
    if m:
        node, x, y, ref = m.groups()
        solo[node] = (int(x), int(y), ref)
        # reversed only valid if node is calculated in duo or pos

    m = re.match(r"(\w+) is between (\w+) and (\w+)", line)
    if m:
        node, ref1, ref2 = m.groups()
        duo[node] = (ref1, ref2)

    m = re.match(r"(\w+) is at (\d+),(\d+)", line)
    if m:
        node, x, y = m.groups()
        pos[node] = (int(x), int(y))

q = ["X"]
nodes = set()
conditions = []
while q:
    node = q.pop()
    nodes.add(node)

    if node in solo:
        x, y, ref = solo[node]
        conditions.append(("solo", node, ref, x, y))
        if ref not in nodes:
            q.append(ref)

    if node in duo:
        ref1, ref2 = duo[node]
        conditions.append(("duo", node, ref1, ref2))
        for n in duo[node]:
            if n not in nodes:
                q.append(n)

    if node in pos:
        x, y = pos[node]
        conditions.append(("pos", node, x, y))

print(len(nodes), len(conditions))

# nm = {n: i for i, n in enumerate(nodes)}

# A = np.zeros((len(nodes), len(conditions)))
# bx = np.zeros((len(nodes)))
# by = np.zeros((len(nodes)))

# for r, con in enumerate(conditions):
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
