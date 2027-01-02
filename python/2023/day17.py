# Part 1 + 2
import itertools
import pathlib
from heapq import heappop, heappush

p_input = pathlib.Path(__file__).with_suffix(".txt").read_text().splitlines()
v_size, h_size = len(p_input), len(p_input[0])
grid = {
    (v, h): int(p_input[v][h])
    for v, h in itertools.product(range(v_size), range(h_size))
}
target = v_size - 1, h_size - 1


def move(point: tuple[int, int], add: tuple[int, int]) -> tuple[int, int]:
    point_y, point_x = point
    add_y, add_x = add
    return point_y + add_y, point_x + add_x


dirs = [(0, 1), (0, -1), (-1, 0), (1, 0)]

for lo, hi in (0, 3), (4, 10):
    state = ((0, 0), (0, 0), hi)
    priority_queue = [(0, state)]
    seen = set()

    while priority_queue:
        cost, (pos, d, cnt) = heappop(priority_queue)
        if pos == target and cnt >= lo:
            break
        for new_dir in dirs:
            new_cnt = cnt + 1 if new_dir == d else 1
            if new_cnt > hi or (new_dir != d and cnt < lo):
                continue
            if (
                (m := move(pos, new_dir)) in grid
                and new_dir != (-d[0], -d[1])
                and (m, new_dir, new_cnt) not in seen
            ):
                heappush(priority_queue, (cost + grid[m], (m, new_dir, new_cnt)))
                seen.add((m, new_dir, new_cnt))

    print(cost)
