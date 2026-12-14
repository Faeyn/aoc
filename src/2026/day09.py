import re
from pathlib import Path

with open(Path(__file__).parent / ".input/day09") as f:
    data = f.read().splitlines()

# data = """F-7#F7
# L.....
# F..JF.
# L..7..
# F.....
# L-J#LJ""".splitlines()

# data = """..........
# .|.F..|...
# ..|....-..
# ...L.F-..J
# L...#...-.
# .....-...|
# ..7#L..|..
# |.........
# ..||..-.-.
# ..........""".splitlines()
datamap = [list(r) for r in data]
h, w = len(datamap), len(datamap[0])

cost = """
| takes 2 microseconds to print.
- takes 3 microseconds to print.
F takes 5 microseconds to print.
7 takes 7 microseconds to print.
L takes 11 microseconds to print.
J takes 13 microseconds to print.""".splitlines()

costs = {}
for line in cost:
    m = re.match(r"(.) takes (\d+) microseconds to print.", line)
    if m:
        symbol, ms = m.groups()
        costs[symbol] = int(ms)

costs["#"] = 0


def calc_cost(m):
    cost = 0
    for r in range(h):
        for c in range(w):
            if m[r][c] in costs:
                cost += costs[m[r][c]] * (1 + r + c * 1000)
    return cost


def left(r, c):
    if c == 0 or datamap[r][c - 1] in "#|J7":
        return "blocked"

    if datamap[r][c - 1] in "-FL":
        return "connected"

    return "unknown"


def right(r, c):
    if c == w - 1 or datamap[r][c + 1] in "FL|#":
        return "blocked"

    if datamap[r][c + 1] in "-J7":
        return "connected"

    return "unkown"


def top(r, c):
    if r == 0 or datamap[r - 1][c] in "LJ-#":
        return "blocked"

    if datamap[r - 1][c] in "|F7":
        return "connected"

    return "unkown"


def bot(r, c):
    if r == h - 1 or datamap[r + 1][c] in "F7-#":
        return "blocked"

    if datamap[r + 1][c] in "|JL":
        return "connected"

    return "unknown"


def defined(r, c):
    t = top(r, c)
    l = left(r, c)
    b = bot(r, c)
    r = right(r, c)

    if (r == "blocked" and b == "blocked") or (l == "connected" and t == "connected"):
        return "J"

    if (r == "blocked" and t == "blocked") or (l == "connected" and b == "connected"):
        return "7"

    if (l == "blocked" and t == "blocked") or (r == "connected" and b == "connected"):
        return "F"

    if (l == "blocked" and b == "blocked") or (r == "connected" and t == "connected"):
        return "L"

    if (l == "blocked" and r == "blocked") or (t == "connected" and b == "connected"):
        return "|"

    if (t == "blocked" and b == "blocked") or (l == "connected" and r == "connected"):
        return "-"

    return "."


has_changed = True
while has_changed:
    has_changed = False
    for r in range(h):
        for c in range(w):
            ch = datamap[r][c]
            if ch == ".":
                ch_n = defined(r, c)

                if ch_n != ".":
                    datamap[r][c] = ch_n
                    has_changed = True


for line in datamap:
    print("".join(line))


def next_coord(shape, r, c, r_p, c_p):
    if shape == "|":
        return (r + (r - r_p), c)

    if shape == "-":
        return (r, c + (c - c_p))

    if shape == "J":
        return (r - 1, c) if r == r_p else (r, c - 1)

    if shape == "F":
        return (r + 1, c) if r == r_p else (r, c + 1)

    if shape == "L":
        return (r - 1, c) if r == r_p else (r, c + 1)

    if shape == "7":
        return (r + 1, c) if r == r_p else (r, c - 1)

    assert AssertionError("All characters covered")
    return (0, 0)


def get_shape(r, c, r_p, c_p, r_n, c_n):
    # From top
    if r == r_p + 1 and c == c_p:
        if r_n == r + 1 and c == c_n:
            return "|"

        if r_n == r and c_n == c - 1:
            return "J"

        if r_n == r and c_n == c + 1:
            return "L"

    # From bot
    if r == r_p - 1 and c == c_p:
        if r_n == r - 1 and c_n == c:
            return "|"

        if r_n == r and c_n == c - 1:
            return "7"

        if r_n == r and c_n == c + 1:
            return "F"

    # From left
    if r == r_p and c == c_p + 1:
        if r_n == r - 1 and c_n == c:
            return "J"

        if r_n == r + 1 and c_n == c:
            return "7"

        if r_n == r and c_n == c + 1:
            return "-"

    # From right
    if r == r_p and c == c_p - 1:
        if r_n == r - 1 and c_n == c:
            return "L"

        if r_n == r + 1 and c_n == c:
            return "F"

        if r_n == r and c_n == c - 1:
            return "-"


def check_invalide_next_node(v, r, c, r_p, c_p):
    blocked = 0
    ends = 1
    for r_n, c_n in [(r, c + 1), (r, c - 1), (r - 1, c), (r + 1, c)]:
        if (r_n, c_n) == (r_p, c_p):
            continue

        if not (0 <= r_n < h) or not (0 <= c_n < w):
            blocked += 1
            continue

        shape = v.get((r_n, c_n)) if (r_n, c_n) in v else datamap[r_n][c_n]

        if (r_n, c_n) == (r, c + 1):
            if shape in "-J7":
                ends += 1

            if shape in "|FL#":
                blocked += 1

        if (r_n, c_n) == (r, c - 1):
            if shape in "-LF":
                ends += 1

            if shape in "|J7#":
                blocked += 1

        if (r_n, c_n) == (r + 1, c):
            if shape in "|LJ":
                ends += 1

            if shape in "-F7#":
                blocked += 1

        if (r_n, c_n) == (r - 1, c):
            if shape in "|F7":
                ends += 1

            if shape in "-LJ#":
                blocked += 1

    return ends > 2 or blocked > 2


def valid_next_coords(v, r, c, r_p, c_p):
    valid_coords = []
    if datamap[r][c] != ".":
        return [next_coord(datamap[r][c], r, c, r_p, c_p)]

    for r_n, c_n in [(r, c + 1), (r, c - 1), (r - 1, c), (r + 1, c)]:
        if not (0 <= r_n < h) or not (0 <= c_n < w):
            continue

        if (r_n, c_n) in (r_p, c_p):
            continue

        if (r_n, c_n) in v:
            continue

        if check_invalide_next_node(v, r_n, c_n, r, c):
            continue

        shape_n = datamap[r_n][c_n]
        # Check if the exit is blocked
        if (r_n, c_n) == (r, c + 1) and shape_n in "|FL":
            continue

        if (r_n, c_n) == (r, c - 1) and shape_n in "|J7":
            continue

        if (r_n, c_n) == (r + 1, c) and shape_n in "-7F":
            continue

        if (r_n, c_n) == (r - 1, c) and shape_n in "-LJ":
            continue

        # Check if the move is forced
        if (r_n, c_n) == (r, c + 1) and shape_n in "-J7":
            return [(r_n, c_n)]

        if (r_n, c_n) == (r, c - 1) and shape_n in "-LF":
            return [(r_n, c_n)]

        if (r_n, c_n) == (r - 1, c) and shape_n in "|F7":
            return [(r_n, c_n)]

        if (r_n, c_n) == (r + 1, c) and shape_n in "|JL":
            return [(r_n, c_n)]

        valid_coords.append((r_n, c_n))
    return valid_coords


def dfs(visited, r, c, r_p, c_p, layer):
    if len(visited.keys()) == w * h:
        return True, visited

    while True:
        vnc = valid_next_coords(visited, r, c, r_p, c_p)
        if len(vnc) == 1:
            r_n, c_n = vnc[0]
            if (r_n, c_n) in visited:
                break
            shape = get_shape(r, c, r_p, c_p, r_n, c_n)
            visited = visited | {(r, c): shape}
            r, c, r_p, c_p = r_n, c_n, r, c
            if len(visited.keys()) == w * h:
                return True, visited
        else:
            break

    for r_n, c_n in valid_next_coords(visited, r, c, r_p, c_p):
        shape = get_shape(r, c, r_p, c_p, r_n, c_n)
        found, visited_n = dfs(visited | {(r, c): shape}, r_n, c_n, r, c, layer + 1)
        if found:
            return found, visited_n

    return False, {}


visited = {}
for r, row in enumerate(datamap):
    for c, cell in enumerate(row):
        if cell == "#":
            visited[(r, c)] = "#"

visited.update({(0, 0): "F", (1, 0): "|"})

input()
solved, coords = dfs(visited, 1, 0, 0, 0, 0)

print(solved)

cost = 0
for (r, c), shape in coords.items():
    cost += costs[shape] * (1 + r + c * 1000)

print(cost)

"""
F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J
"""
