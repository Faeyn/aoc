import re
from pathlib import Path

with open(Path(__file__).parent / ".input/day09") as f:
    data = f.read().splitlines()

data = """...#..
......
F...F.
L..7..
......
...#..
""".splitlines()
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


print(calc_cost(datamap))

for line in datamap:
    print("".join(line))


def dfs(visited):
    ch, r, c = visited[-1]

    if visited == all_nodes_list:
        return visited

    for option in every_valid_option(ch, r, c):
        dfs(visited + [(symbol, r, c)])

    return False
