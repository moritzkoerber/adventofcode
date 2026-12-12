# Part 1
import itertools
import pathlib

p_input = pathlib.Path(__file__).with_suffix(".txt").read_text().splitlines()

size = len(p_input)
trees = {
    (v, h)
    for v, h in itertools.product(range(size), range(size))
    if p_input[v][h] == "#"
}


print(
    sum(
        x1 < x2
        and y1 == y2
        and (y1 + x2 - x1, x1) in trees
        and (y1 + x2 - x1, x2) in trees
        for (y1, x1), (y2, x2) in itertools.product(trees, trees)
    )
)

# Part 2
print(
    sum(
        x1 < x2
        and y1 <= y2
        and (y1 + x2 - x1, x1 - (y2 - y1)) in trees
        and (y2 + x2 - x1, x2 - (y2 - y1)) in trees
        for (y1, x1), (y2, x2) in itertools.product(trees, trees)
    )
)
