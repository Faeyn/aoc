import re
from collections import defaultdict
from pathlib import Path

with open(Path(__file__).parent / ".input/day07") as f:
    data = f.read().splitlines()

pos, solo, duo, ext, ext2 = {}, {}, {}, defaultdict(list), {}

for line in data:
    m = re.match(r"(\w+) is ([+-]?\d+),([+-]\d+) from (\w+)", line)
    if m:
        node, x, y, ref = m.groups()
        solo[node] = (int(x), int(y), ref)
        ext2[ref] = (-int(x), -int(y), node)

    m = re.match(r"(\w+) is between (\w+) and (\w+)", line)
    if m:
        node, ref1, ref2 = m.groups()
        duo[node] = (ref1, ref2)
        ext[ref1].append([node, ref2])
        ext[ref2].append([node, ref1])

    m = re.match(r"(\w+) is at (\d+),(\d+)", line)
    if m:
        node, x, y = m.groups()
        pos[node] = (int(x), int(y))


for find in ["SHOVEL", "X"]:
    q = [find]
    visited = set()
    while q:
        node = q.pop()

        print(len(q))

        # if find == "X":
        #     input()
        #     print(q, node)

        if node in pos:
            continue

        if node in solo:
            (x, y, ref) = solo[node]
            if ref in pos:
                pos[node] = (x + pos[ref][0], y + pos[ref][1])
            else:
                for n in [node, ref]:
                    if n not in q and n not in pos:
                        q = [n] + q
                        visited.add(n)

        if node in duo:
            ref1, ref2 = duo[node]
            if ref1 in pos and ref2 in pos:
                p1, p2 = pos[ref1], pos[ref2]
                pos[node] = (int((p1[0] + p2[0]) / 2), int((p1[1] + p2[1]) / 2))
            else:
                for n in [node, ref1, ref2]:
                    if n not in q and n not in pos:
                        q = [n] + q
                        visited.add(n)

        if node in ext2:
            (x, y, ref) = ext2[node]
            if ref in pos:
                pos[node] = (x + pos[ref][0], y + pos[ref][1])
            else:
                for n in [node, ref]:
                    if n not in q and n not in pos:
                        q = [n] + q
                        visited.add(n)

        if node in ext:
            for pairs in ext[node]:
                ref1, ref2 = pairs
                if ref1 in visited and ref2 in visited:
                    continue

                if ref1 in pos and ref2 in pos:
                    p_mid, p_ref = pos[ref1], pos[ref2]
                    pos[node] = (
                        int(p_mid[0] * 2 - p_ref[0]),
                        int(p_mid[1] * 2 - p_ref[1]),
                    )
                else:
                    for n in [node, ref1, ref2]:
                        if n not in q and n not in pos:
                            q = [n] + q

    print(find, pos[find])
