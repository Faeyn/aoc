from itertools import product
from pathlib import Path

f = open(Path(__file__).parent / ".input/day03")  # pyright: ignore[reportCallIssue]
data = f.read().split()
f.close()

w = len(data[0])
h = len(data)


trees_loc = []
for r_i in range(w):
    for c_i in range(h):
        if data[r_i][c_i] == "#":
            trees_loc.append((r_i, c_i))


part1 = 0
for r, c in trees_loc:
    for offset_r, offset_c in zip(range(1, h - r), range(1, w - c)):
        offset_max = max(offset_r, offset_c)

        if (
            data[r + offset_max][c + offset_max] == "#"
            and data[r][c + offset_max] == "#"
            and data[r + offset_max][c] == "#"
        ):
            part1 += 1


print("Part1", part1, 336)

part2 = 0
for r, c in trees_loc:
    for offset_r, offset_c in product(range(0, h - r), range(1, w - c)):
        if c - offset_r >= 0 or r + offset_r + offset_c < h:
            continue

        if (
            data[r + offset_r][c + offset_c] == "#"
            and data[r + offset_c][c - offset_r] == "#"
            and data[r + offset_c + offset_r][c - offset_r + offset_c] == "#"
        ):
            part2 += 1


# for r, c in trees_loc:
#     for r_n in range(r + 1, h):
#         for c_n in range(c, w):
#             if data[r_n][c_n] == "#":
#                 offset_r = r_n - r
#                 offset_c = c_n - c

#                 if (
#                     r + offset_c >= h
#                     or r_n + offset_c >= h
#                     or c - offset_r < 0
#                     or c_n - offset_r < 0
#                 ):
#                     continue

#                 if (
#                     data[r + offset_c][c - offset_r] == "#"
#                     and data[r_n + offset_c][c_n - offset_r] == "#"
#                 ):
#                     part2 += 1

print("Part2", part2, 1548)
