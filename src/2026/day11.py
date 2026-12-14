import re
from collections import defaultdict
from operator import add, gt, lt, sub
from pathlib import Path

with open(Path(__file__).parent / ".input/day11") as f:
    data = f.read().splitlines()

data = """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359""".splitlines()

pattern = r"acc = (acc|-?\d+) ([-+]) (acc|-?\d+)(?: if (acc|-?\d+) ([><]) (acc|-?\d+))?"
ops = {"+": add, "-": sub, ">": gt, "<": lt}
insts = []
insts_inv = []
conds = []
gs = []

for line in data:
    m = re.match(pattern, line)
    if m:
        g = m.groups()
        gs.append(g)

        def make_inst(g):
            def val(v, acc):
                return acc if v == "acc" else int(v)

            def inst(acc):
                if g[3] is None or ops[g[4]](val(g[3], acc), val(g[5], acc)):
                    return ops[g[1]](val(g[0], acc), val(g[2], acc))
                return acc

            return inst

        insts.append(make_inst(g))

        def make_inst_inv(g):
            def any_val():
                return int(g[0]) if g[2] == "acc" else int(g[2])

            def instruction(val):
                if g[1] == "+":
                    return val - any_val()
                else:
                    return int(g[0]) - val if g[2] == "acc" else val - int(g[2])

            return instruction

        def make_cond(g):
            def cond(val):
                if g[4] == None:
                    return g[4], int("inf")
                elif g[4] == "<":
                    return (
                        (lt(val, int(g[5])), int(g[5]))
                        if g[3] == "acc"
                        else (gt(val, int(g[3])), int(g[3]))
                    )
                else:
                    return (
                        (gt(val, int(g[5])), int(g[5]))
                        if g[3] == "acc"
                        else (lt(val, int(g[3])), int(g[3]))
                    )

            return cond

        conds.append(make_cond(g))
        insts.append(make_inst_inv(g))


def code(p1):
    for inst in insts:
        p1 = inst(p1)
    return p1


print("Part1: ", code(2026))

ranges = defaultdict(list)
ranges[12].append((2026, 2027))


choke = len(insts)
for idx in range(len(insts), 0, -1):
    input()
    print(idx, ranges[idx])
    g = gs[idx - 1]

    for i in range(idx - 1, choke):
        inst = insts_inv[idx - 1]
        con, val = conds[idx - 1]

        for l, u in ranges[idx]:
            l = l if con(l) else val
            u = u if con(u) else val
            ranges[idx - 1].append((inst(l), inst(u)))

    if g[3] is None:  # Choke point
        choke = idx - 1

data = """
0 acc = acc + 48 if acc < 460
1 acc = 1538 - acc
2 acc = 2109 - acc if acc > 1055
3 acc = acc + 513
4 acc = acc + -8 if acc > 1554
5 acc = 3937 - acc
6 acc = 4773 - acc if acc > 2385
7 acc = acc + 1 if acc > 2380
8 acc = 4765 - acc if acc < 2382
9 acc = acc + -1 if acc < 2384
10 acc = 4769 - acc if acc < 2385
11 acc = acc + -359""".splitlines()
