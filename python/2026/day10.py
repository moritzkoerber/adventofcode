# Part 1 + 2
import itertools
import math
import pathlib
from heapq import heappop, heappush

p_input = pathlib.Path(__file__).with_suffix(".txt").read_text().split("\n\n")

total1 = total2 = 1
for grid in p_input:
    grid = grid.splitlines()
    v_size = len(grid)
    h_size = len(grid[0])
    grid_dict = {
        (v, h): grid[v][h] for v, h in itertools.product(range(v_size), range(h_size))
    }
    robots = tuple(k for k, v in grid_dict.items() if v == "@")
    targets = {k for k, v in grid_dict.items() if v == "S"}

    distances = {}
    for cnt in itertools.count():
        if not targets:
            break
        distances |= dict.fromkeys(targets, cnt)
        targets = {
            (pos[0] + dy, pos[1] + dx)
            for pos in targets
            for dy, dx in [(1, 0), (-1, 0), (0, 1), (0, -1)]
            if grid_dict.get((pos[0] + dy, pos[1] + dx))
            and grid_dict[pos[0] + dy, pos[1] + dx] != "#"
        } - set(distances)

    total1 *= sum(distances[robot] for robot in robots)

    queue = []
    best = {robots: 0}
    priority = max(distances[robot] for robot in robots)
    heappush(queue, (priority, 0, robots))

    while queue:
        priority, cnt, robots = heappop(queue)
        if cnt > best[robots]:
            continue

        if all(grid_dict[robot] == "S" for robot in robots):
            total2 *= cnt
            break

        for dy, dx in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            next_pos = []
            for pos in robots:
                m = pos[0] + dy, pos[1] + dx
                if m in grid_dict and grid_dict[m] != "#":
                    next_pos.append(m)
                else:
                    next_pos.append(pos)
            next_pos = tuple(next_pos)
            h = max(distances[pos] for pos in next_pos)
            if (new_cnt := cnt + 1) < best.get(next_pos, math.inf):
                best[next_pos] = new_cnt
                heappush(queue, (new_cnt + h, new_cnt, next_pos))

print(total1, total2)
