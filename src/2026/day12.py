import heapq
import re
from itertools import permutations
from pathlib import Path
from pprint import pprint
from sys import maxsize

mvs = [(-1, 0), (0, 1), (1, 0), (0, -1)]
top, rgt, bot, lft = mvs


def parse_data(file):
    with open(Path(__file__).parent / f".input/{file}") as f:
        data = f.read()

    pattern = r'Room "(\w)":'
    output = {}
    for room in data.split("\n\n\n"):
        room_name_block, recursion_block, mundane_block = room.split("\n\n")

        room_name = "error"

        m = re.match(pattern, room_name_block.splitlines()[0])
        if m:
            room_name = m.groups()[0]
            output[room_name] = {}

        assert room_name != "error"

        output[room_name]["r"] = recursion_block.splitlines()
        output[room_name]["m"] = mundane_block.splitlines()

    return output


def where_am_i(data, coord_layers):
    room = "T"
    for idx, coord in enumerate(coord_layers):
        t = "m" if idx == 9 else "r"
        room = data[room][t][coord[0]][coord[1]]
        print(t, coord, room)

    return room


def bfs_m(chart, start, end):
    w = len(chart[0])
    h = len(chart)

    q = [(0, start)]
    visited = set()
    while q:
        step, (r, c) = q.pop(0)
        if (r, c) == end:
            return step + 1  # Move to the next room

        for rd, cd in mvs:
            rn, cn = r + rd, c + cd

            if not (0 <= rn < h) or not (0 <= cn < w):
                continue

            if chart[rn][cn] == "#":
                continue

            if (rn, cn) not in visited:
                q.append((step + 1, (rn, cn)))
                visited.add((rn, cn))

    return maxsize


def bfs_r(chart, start, edges):
    w = len(chart[0])
    h = len(chart)
    dir_inv = {top: bot, rgt: lft, bot: top, lft: rgt}

    q = []
    heapq.heappush(q, (0, start, lft))
    visited = set()
    while q:
        step, (r, c), o = heapq.heappop(q)
        print(step, (r, c), o, q)
        room = chart[r][c]
        if c == w and o == lft:
            return step

        for md in mvs:
            rn, cn = r + md[0], c + md[1]
            if md == o:
                continue

            if not (0 <= rn < h) or not (0 <= cn < w):
                continue

            stepsize = edges[room][(o, md)]

            if (rn, cn) not in visited and stepsize != maxsize:
                heapq.heappush(
                    q,
                    (min(maxsize, step + stepsize), (rn, cn), dir_inv[md]),
                )
                visited.add((rn, cn))


def comp_edges(data):
    w = len(data["T"]["r"][0])
    h = len(data["T"]["r"])
    wm = int(w / 2)
    hm = int(h / 2)

    entrances = {top: (0, wm), rgt: (hm, w - 1), bot: (h - 1, wm), lft: (hm, 0)}

    edges = {}
    for room_name, room_data in data.items():
        edges[room_name] = {}

        for start, end in permutations(mvs, 2):
            steps = bfs_m(room_data["m"], entrances[start], entrances[end])
            edges[room_name][(start, end)] = steps

    return edges


if __name__ == "__main__":
    data_set = "day12"
    data_set = "day12_ex"
    data = parse_data(data_set)
    edges = comp_edges(data)

    w = len(data["T"]["r"][0])
    h = len(data["T"]["r"])
    wm = int(w / 2)
    hm = int(h / 2)

    entrances = {"t": (0, wm), "r": (hm, w - 1), "b": (h - 1, wm), "l": (hm, 0)}

    pprint(edges["T"])

    print(bfs_r(data["T"]["r"], (2, 0), edges))
