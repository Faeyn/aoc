from datetime import datetime
from itertools import zip_longest
from pathlib import Path


def verify_bar(code: str, min_set: int) -> bool:
    build = ["."] * min_set
    for idx, ch in enumerate(code):
        if ch == "?":
            continue

        pos = idx % min_set

        if build[pos] not in [".", ch]:
            return False

        build[pos] = ch
    return True


def find_min_set(code: str) -> int:
    for i in range(1, len(code) + 1):
        if verify_bar(code, i):
            return i
    raise AssertionError("No solution found, there is always an solution")


if __name__ == "__main__":
    with open(Path(__file__).parent / ".input/day04") as f:  # pyright: ignore[reportCallIssue]
        data = f.read().split()

    # data = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]

    part1 = 0
    for code in data:
        part1 += find_min_set(code)

    start_time = datetime.now()
    print("Part1: ", part1, datetime.now() - start_time)

    start_time = datetime.now()
    print("Part2: ", find_min_set("".join(data)), datetime.now() - start_time)
