from collections import defaultdict
from pathlib import Path

with open(Path(__file__).parent / ".input/day06") as f:  # pyright: ignore[reportCallIssue]
    data = f.read().split()

# print(len(data))

# data = """
# 7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3
# """.split()

connections = defaultdict(list)
for line in data:
    base, cons = line.split("-")
    cons = cons.split(",")
    connections[base].extend(cons)
    for con in cons:
        connections[con].append(base)

corners, edges, centers = [], [], []

for k, v in connections.items():
    if len(v) == 2:
        corners.append(k)
    elif len(v) == 3:
        edges.append(k)
    else:
        centers.append(k)


pos = defaultdict(lambda: 0)

p = 2

nodes = [(0, 0, corners[p])]
pos[(0, 0)] = corners[p]

while nodes:
    r, c, n = nodes.pop()

    for n_n in connections[n]:
        if n_n in edges and pos[(r, c - 1)] != n_n:
            nodes.append((r, c + 1, n_n))
            pos[(r, c + 1)] = n_n
            break

        if n_n in corners and pos[(r, c - 1)] != n_n:
            pos[(r, c + 1)] = n_n
            break

nodes = [(0, 0, corners[p])]
while nodes:
    r, c, n = nodes.pop()

    for n_n in connections[n]:
        if n_n in edges and pos[(r - 1, c)] != n_n and pos[r, c + 1] != n_n:
            nodes.append((r + 1, c, n_n))
            pos[(r + 1, c)] = n_n
            break

        if n_n in corners and pos[(r - 1, c)] != n_n:
            pos[(r + 1, c)] = n_n
            break

r = 1
c = 1
max_r, max_c = 0, 0
while set(connections[pos[(r - 1, c)]]) & set(connections[pos[r, c - 1]]):
    while set(connections[pos[(r - 1, c)]]) & set(connections[pos[r, c - 1]]):
        for n in set(connections[pos[(r - 1, c)]]) & set(connections[pos[r, c - 1]]):
            if pos[(r - 1, c - 1)] != n:
                pos[(r, c)] = n
                max_c = max(c, max_c)
                c += 1
                break
    c = 1
    max_r = max(r, max_r)
    r += 1

print(pos[max_r / 2, max_c / 2])


# 47, 30
for coor, id in pos.items():
    if id in ["1", "2", "3", "2026"]:
        print(id, (coor[0] + 34, coor[1] - 6))
