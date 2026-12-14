import heapq
from pathlib import Path

with open(Path(__file__).parent / ".input/day10") as f:
    data = f.read()

# data = """###################
# #@#...#@....#@....#
# #.#.#.#.###.#.#####
# #...#.#.#.#.#.#...#
# #.#####.#.#.#.#.#.#
# #....S#...#S#...#S#
# ###################

# #########################
# #@..#.#@....#@..#.#@....#
# #.###.#.#####.#.#.#####.#
# #.....#.#...#.#.#.#.#...#
# #####.#.#.###.###.#.#.###
# #....S#....S#....S#....S#
# #########################

# #########################
# #@..#...#@....#.#@......#
# #.#.#.#.#.#####.#.#.#####
# #.#...#.#.#.....#.#.....#
# #.#######.#.###.#.#####.#
# #...#...#.#...#.#.#...#.#
# #.#.#.###.###.#.#.###.#.#
# #.#....S#.....#S#...#..S#
# #########################"""

maps = [map.splitlines() for map in data.split("\n\n")]

part1 = 1
for m in maps:
    bots = []
    for r, row in enumerate(m):
        for c, cell in enumerate(row):
            if cell == "@":
                bots.append((0, r, c))

    p = 0
    for bot in bots:
        q = [bot]
        visited = {(bot[1], bot[2])}
        while q:
            step, r, c = q.pop(0)

            if m[r][c] == "S":
                p += step
                break

            for r_n, c_n in [(r, c + 1), (r, c - 1), (r - 1, c), (r + 1, c)]:
                if (r_n, c_n) in visited:
                    continue

                if m[r_n][c_n] == "#":
                    continue

                visited.add((r_n, c_n))
                q.append((step + 1, r_n, c_n))
    part1 *= p

print(part1)


m = maps[0]

bots = []
sltrs = []

for r, row in enumerate(m):
    for c, cell in enumerate(row):
        if cell == "@":
            bots.append((r, c))
        if cell == "S":
            sltrs.append((r, c))
bspairs = [(b, s) for b, s in zip(bots, sltrs)]

print(bspairs)
