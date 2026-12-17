import heapq
import re
from collections import defaultdict, deque
from itertools import permutations
from math import inf
from pathlib import Path
from pprint import pprint
from sys import maxsize

mvs = [(-1, 0), (0, 1), (1, 0), (0, -1)]
top, rgt, bot, lft = mvs
dir_inv = {top: bot, rgt: lft, bot: top, lft: rgt}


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


def create_current_loc(data):
    def current_loc(coord_layers):
        room = "T"
        for coord in coord_layers:
            room = data[room]["r"][coord[0]][coord[1]]
        return room

    return current_loc


def create_move(data):
    def move(coord_layers, dir):
        w = len(data["T"]["r"][0])
        h = len(data["T"]["r"])

        cl_new = [x for x in coord_layers]
        layer = len(coord_layers) - 1

        while layer >= 0:
            r, c = cl_new[layer]
            rn, cn = r + dir[0], c + dir[1]
            cl_new[layer] = (rn % h, cn % h)
            if not (0 <= rn < h) or not (0 <= cn < w):
                layer -= 1
            else:
                return True, tuple(cl_new)
        return False, tuple([x for x in coord_layers])

    return move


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


def comp_edges(data):
    w = len(data["T"]["r"][0])
    h = len(data["T"]["r"])
    wm = int(w / 2)
    hm = int(h / 2)

    entrances = {top: (0, wm), rgt: (hm, w - 1), bot: (h - 1, wm), lft: (hm, 0)}

    edges = {}
    for room_name, room_data in data.items():
        edges[room_name] = defaultdict(dict)

        for start, end in permutations(mvs, 2):
            steps = bfs_m(room_data["m"], entrances[start], entrances[end])
            if steps == maxsize:
                continue
            edges[room_name][start].update({end: steps})

    return edges


def check_edge(chart, start, edges):
    parent = {start: None}
    exits = set()
    best_move = {}
    q = []
    heapq.heappush(q, (0, start, lft))
    while q:
        weight, (r, c), o = heapq.heappop(q)
        room = chart[r][c]

        if (r == 0 or r == h - 1 or c == 0 or c == w - 1) and (r, c) != start:
            exits.add((r, c))

        for side, cost in edges[room][o].items():
            rd, cd = side
            rn, cn = r + rd, c + cd
            nn = (rn, cn)
            weight += cost

            if nn not in best_move or best_move[nn] >= weight:
                parent[nn] = (r, c, o, side)
                heapq.heappush(q, (weight, nn, dir_inv[o]))

    def rebuild(node):
        path = []
        while node is not None:
            path.append(node)
            node = parent[node]
        return path[::-1]

    return


# def comp_edges_r(data, edges_m):
#     w = len(data["T"]["r"][0])
#     h = len(data["T"]["r"])

#     edges = {}
#     for room_name, room_data in data.items():
#         edges[room_name] = {}

#         for c in [0, w-1]:
#             for r in range(h):


#         for r in [0, h-1]:
#             for c in range(h):


#     return edges


def weight(steps, pos, w):
    remain = 0
    for i, pos in enumerate(pos[::-1]):
        _, c = pos
        remain += w**i * (w - 1 - c)
    return steps + remain


def reached_end(pos, w):
    return all(c == w - 1 for _, c in pos)


def a_search(pos, w, current_loc, move, edges):
    q = []
    heapq.heappush(q, (weight(0, pos, w), 0, pos, lft))
    best_steps = {pos: 0}

    while q:
        _, steps, pos, o = heapq.heappop(q)

        if steps > best_steps[pos]:
            continue

        if reached_end(pos, w):
            dist = edges[current_loc(pos)][(o, (0, 1))]
            if dist != maxsize:
                return steps + dist - 1

        for mv in mvs:
            f, cl_n = move(pos, mv)
            if not f or mv == o:
                continue

            dist = edges[current_loc(pos)][(o, mv)]

            if dist == maxsize:
                continue

            new_steps = steps + dist
            if new_steps < best_steps.get(cl_n, inf):
                best_steps[cl_n] = new_steps
                heapq.heappush(
                    q, (weight(new_steps, cl_n, w), new_steps, cl_n, dir_inv[mv])
                )


if __name__ == "__main__":
    data_set = "day12"
    data_set = "day12_ex"
    data = parse_data(data_set)

    w = len(data["T"]["r"][0])
    h = len(data["T"]["r"])
    wm = int(w / 2)
    hm = int(h / 2)

    edges = comp_edges(data)
    current_loc = create_current_loc(data)
    move = create_move(data)

    pprint(edges)
    # edges_r = comp_edges_r(data, edges)

    # pprint(edges_r)

    # pos = [(hm, 0)] * 9
    # pos = tuple(pos)
    # steps = a_search(pos, w, current_loc, move, edges)
    # print(steps)
