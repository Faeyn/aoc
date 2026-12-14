data = """.....
.###.
.###.
.####
.....
""".splitlines()

w, h = len(data[0]), len(data)


def dfs(visited, r, c):
    print(r, c)

    if (r, c) == (h - 1, w - 1):
        return True, visited

    for r_n, c_n in [(r, c + 1), (r, c - 1), (r - 1, c), (r + 1, c)]:
        if (r_n, c_n) in visited:
            continue

        if not (0 <= r_n < h) or not (0 <= c_n < w):
            continue

        if data[r_n][c_n] == "#":
            continue

        found, new_visited = dfs(visited + [(r_n, c_n)], r_n, c_n)
        if found:
            return found, new_visited

    return False, []


print(dfs([], 0, -1))
