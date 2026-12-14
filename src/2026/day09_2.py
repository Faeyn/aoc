import re
from itertools import combinations, product
from pathlib import Path

with open(Path(__file__).parent / ".input/day09") as f:
    data = f.read().splitlines()

data = """...#..
......
F...F.
L..7..
......
...#..""".splitlines()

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

for line in datamap:
    print("".join(line))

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
costs["."] = 0


t, r, b, l = (-1, 0), (0, 1), (1, 0), (0, -1)
mi = {t: b, r: l, b: t, l: r}

shapes = {
    "7": {t: "b", r: "b", b: "c", l: "c"},
    "-": {t: "b", r: "c", b: "b", l: "c"},
    "F": {t: "b", r: "c", b: "c", l: "b"},
    "J": {t: "c", r: "b", b: "b", l: "c"},
    "|": {t: "c", r: "b", b: "c", l: "b"},
    "L": {t: "c", r: "c", b: "b", l: "b"},
    "#": {t: "b", r: "b", b: "b", l: "b"},
    ".": {t: "?", r: "?", b: "?", l: "?"},
}
d_hash = lambda x: "".join([x[d] for d in [t, r, b, l]])
shapes_inv = {d_hash(v): k for k, v in shapes.items()}

calc_cost = lambda m: sum(
    [
        costs[shapes_inv.get(d_hash(d), ".")] * (1 + r_idx + c_idx * 1000)
        for (r_idx, c_idx), d in m.items()
    ]
)

gates = {}
for r_idx, row in enumerate(datamap):
    for c_idx, cell in enumerate(row):
        gates[(r_idx, c_idx)] = shapes[cell].copy()

        if r_idx == 0:
            gates[(r_idx, c_idx)][t] = "b"

        if r_idx == h - 1:
            gates[(r_idx, c_idx)][b] = "b"

        if c_idx == 0:
            gates[(r_idx, c_idx)][l] = "b"

        if c_idx == w - 1:
            gates[(r_idx, c_idx)][r] = "b"

side = [t, r, b, l]


def update_defined(g):
    updated = False
    for d in g.values():
        for s1, s2 in combinations(side, 2):
            s3, s4 = (x for x in side if x not in (s1, s2))
            for ch1, ch2 in zip("bc", "cb"):
                if (
                    d[s1] == ch1
                    and d[s2] == ch1
                    and d[s3] in (ch2, "?")
                    and d[s4] in (ch2, "?")
                ):
                    if d[s3] != ch2:
                        d[s3] = ch2
                        updated = True

                    if d[s4] != ch2:
                        d[s4] = ch2
                        updated = True

    return updated


def update_neighbors(coor, gates):
    r_idx, c_idx = coor
    has_updated = []
    for (rm, cm), val in gates[coor].items():
        if (
            val != "?"
            and (r_idx + rm, c_idx + cm) in gates
            and gates[(r_idx + rm, c_idx + cm)][mi[(rm, cm)]] != val
        ):
            has_updated.append((r_idx + rm, c_idx + cm))
            gates[(r_idx + rm, c_idx + cm)][mi[(rm, cm)]] = val
    return has_updated


def update(gates):
    has_updated = True
    while has_updated:
        has_updated = False
        for coor in gates:
            has_updated = len(update_neighbors(coor, gates)) > 0 or has_updated
        has_updated = update_defined(gates) or has_updated


update(gates)

ans_map = [[x for x in y] for y in datamap]

for (r_idx, c_idx), d in gates.items():
    ans_map[r_idx][c_idx] = shapes_inv.get(d_hash(d), ".")

print(calc_cost(gates))


def all_gates_valid(g):
    for coor, d in g.items():
        h = d_hash(d)
        if (h.count("c") > 2 or h.count("c") + h.count("?") < 2) and datamap[coor[0]][
            coor[1]
        ] != "#":
            return False
    return True


def is_complete(g):
    return all("?" not in d_hash(d) for d in g.values())


def print_gates(g):
    for (r_idx, c_idx), d in g.items():
        ans_map[r_idx][c_idx] = shapes_inv.get(d_hash(d), ".")

    for line in ans_map:
        print("".join(line))


print("LOOP")


def dfs(gates, r, c, r_p, c_p):
    if is_complete(gates):
        return True, gates

    moves = [move for move, state in d.items() if state in ("?")]

    for move in moves:
        new_gates = {k: v.copy() for k, v in gates}
        new_gates[move] = "c"
        found, new_gates = dfs(new_gates,

    return False, {}


for coor, d in gates.items():
    if d_hash(d).count("?") == 0:
        continue

    input()
    moves = [move for move, state in d.items() if state == "?"]

    print(coor, d, moves)
    valid_options = []
    for x in moves:
        new_gates = {k: v.copy() for k, v in gates.items()}
        new_gates[coor][x] = "c"

        update(new_gates)
        print(x)
        # print_gates(new_gates)
        print(all_gates_valid(new_gates))
        if all_gates_valid(new_gates):
            valid_options.append((coor, x))

    assert len(valid_options) >= 1

#     if len(valid_options) == 1:
#         print("hit")
#         coor, x = valid_options[0]
#         gates[coor][x] = "c"
#         update(gates)
#         break

# complete = is_complete(gates)
# print(complete)
