from pathlib import Path


def verify_bar(code, min_set):
    build = ["."] * min_set
    for idx, ch in enumerate(code):
        if ch == "?":
            continue

        pos = idx % min_set

        if build[pos] not in [".", ch]:
            return False

        build[pos] = ch
    return True


def find_min_set(code):
    for i in range(1, len(code) + 1):
        if verify_bar(code, i):
            return i
    raise Exception("No solution found")


if __name__ == "__main__":
    with open(Path(__file__).parent / ".input/day04") as f:  # pyright: ignore[reportCallIssue]
        data = f.read().split()

    # data = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]

    part1 = 0
    for code in data:
        part1 += find_min_set(code)

    print("Part1: ", part1)
    print("Part2: ", find_min_set("".join(data)))
