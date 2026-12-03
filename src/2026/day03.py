from pathlib import Path

f = open(Path(__file__).parent / ".input/day03")  # pyright: ignore[reportCallIssue]
data = f.read().split()
f.close()

w = len(data[0])
h = len(data)


part1 = 0

trees_loc = []
for r_i in range(w):
    for c_i in range(h):
        if data[r_i][c_i] == "#":
            trees_loc.append((r_i, c_i))

for r, c in trees_loc:
    for r_n in range(r + 1, h):
        if data[r_n][c] == "#":
            offset = r_n - r

            if c + offset >= w:
                continue

            if data[r][c + offset] == "#" and data[r_n][c + offset] == "#":
                part1 += 1

print(part1)
part2 = 0
for r, c in trees_loc:
    for r_n in range(r + 1, h):
        for c_n in range(c, w):
            if data[r_n][c_n] == "#":
                offset_r = r_n - r
                offset_c = c_n - c

                if (
                    r + offset_c >= h
                    or r_n + offset_c >= h
                    or c - offset_r < 0
                    or c_n - offset_r < 0
                ):
                    continue

                if (
                    data[r + offset_c][c - offset_r] == "#"
                    and data[r_n + offset_c][c_n - offset_r] == "#"
                ):
                    part2 += 1
print(part2)
