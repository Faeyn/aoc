from math import ceil, sqrt
from pathlib import Path

with open(Path(__file__).parent / ".input/day08") as f:
    data = f.read().splitlines()

# data = """Seed: abcde
# Password start: 60
# Password length: 8""".splitlines()

seed, start, length = [line.split(": ")[-1] for line in data]

start = int(start)
length = int(length)


def abc(c):
    c = -2 * (c - (len(seed) - 1))
    return ceil((-1 + sqrt(1 - 4 * c)) / 2)


def upper_range_step(n):
    return int(n * (n + 1) / 2 + (len(seed) - 1))


for s in [start - 1, start + 100000000000000 - 1]:
    gen = ""
    for i in range(s, s + length):
        idx = i
        while idx >= len(seed):
            n = abc(idx)
            k = upper_range_step(n) - idx
            idx = (n - 1) + k

        gen += seed[idx]

    print(gen)
