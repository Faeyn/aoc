from itertools import product
from pathlib import Path

with open(Path(__file__).parent / ".input/day05") as f:  # pyright: ignore[reportCallIssue]
    data = f.read().split()

print(data)


def oct(s: str) -> str:
    if s == "0":
        return s
    val = int(s)
    output = ""
    while val > 0:
        val, r = divmod(val, 8)
        output = str(r) + output
    return output


buttons = {
    "[0->7]": lambda x: x.replace("0", "7"),
    "[/2]": lambda x: str(int(x) // 2),
    "[1]": lambda x: "1" if x == "0" else x + "1",
    "[*8]": lambda x: str(int(x) * 8),
    "[1->9]": lambda x: x.replace("1", "9"),
    "[oct]": oct,
    "[*7]": lambda x: str(int(x) * 7),
    "[bksp]": lambda x: x[:-1] if len(x) > 1 else "0",
    "[3]": lambda x: "3" if x == "0" else x + "3",
}

part1 = 0

dist = set()
for f1, f2, f3 in product(buttons.values(), repeat=3):
    sol = int(f3(f2(f1("0"))))
    if sol not in dist:
        part1 += sol
        dist.add(sol)

print(part1)

vals = ["0"]
dist = {"0"}
part2 = 0
while vals:
    val = vals.pop()

    for f in buttons.values():
        val_n = f(val)

        if len(val_n) > 4 or val_n in dist:
            continue

        dist.add(val_n)
        vals.append(val_n)
        part2 += int(val_n)

print(part2)
