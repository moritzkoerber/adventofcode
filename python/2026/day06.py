# Part 1
import pathlib
from collections import defaultdict
from itertools import count

p_input = pathlib.Path(__file__).with_suffix(".txt").read_text()

conns = defaultdict(set)

for conn in p_input.splitlines():
    l, r = conn.split("-")
    for s in r.split(","):
        conns[l].add(s)
        conns[s].add(l)


def bfs(start: str) -> dict[str, int]:
    distances = {}
    todo = {start}

    for dist in count():
        if not todo:
            break
        distances |= dict.fromkeys(todo, dist)

        todo = set.union(*(conns[light] for light in todo)) - set(distances)
    return distances


corners = {x for x, y in conns.items() if len(y) == 2}
distances = bfs(corners.pop())
corner2 = min(corners, key=distances.__getitem__)
distances2 = bfs(corner2)
side_length = distances[corner2]

print([k for k in conns if distances[k] == distances2[k] == side_length][0])

# Part 2
actual_positions = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}


def orient(x: int, y: int) -> list[tuple[int, int]]:
    return [(x, y), (-x, y), (x, -y), (-x, -y), (y, x), (-y, x), (y, -x), (-y, -x)]


variants = {}
for k in {*actual_positions, "2026"}:
    x = (side_length + distances[k] - distances2[k]) // 2
    variants[k] = orient(x, distances[k] - x)


def point_diff(point1: tuple[int, int], point2: tuple[int, int]) -> tuple[int, int]:
    x1, y1 = point1
    x2, y2 = point2
    return x2 - x1, y2 - y1


for i, (x, y) in enumerate(variants["2026"]):
    offsets = {point_diff(variants[k][i], pos) for k, pos in actual_positions.items()}

    if len(offsets) == 1:
        dx, dy = offsets.pop()
        print(x + dx, y + dy)
        break
