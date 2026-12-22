# Part 1 + 2
import pathlib
import re
from itertools import combinations

p_input = pathlib.Path(__file__).with_suffix(".txt").read_text()

pos = {}
offsets = {}
inbetween = set()


def link(l: str, r: str, delta: tuple[int, int] = (0, 0)):
    dx, dy = delta
    offsets[l, r] = delta
    offsets[r, l] = -dx, -dy


for location in p_input.splitlines():
    target, line = location.split(" is ")
    if match := re.search(r"at (\d+),(\d+)", line):
        pos[target] = int(match[1]), int(match[2])
    elif match := re.search(r"([+-]\d+),([+-]\d+).*?([A-Z]+)", line):
        dx, dy = int(match[1]), int(match[2])
        link(match[3], target, (dx, dy))
    elif match := re.search(r"between ([A-Z]+) and ([A-Z]+)", line):
        inbetween.add((target, match[1], match[2]))

for (m1, a1, a2), (m2, b1, b2) in combinations(inbetween, 2):
    diff = {a1, a2} ^ {b1, b2}
    if not diff:
        link(m1, m2)
    if m1 == m2 and len(diff) == 2:
        left, right = diff
        link(left, right)
    for u, v in ((b1, b2), (b2, b1)):
        delta = offsets.get((a1, u))
        if delta and delta == offsets.get((a2, v)):
            link(m1, m2, delta)

while not {"SHOVEL", "X"} <= pos.keys():
    for (o1, o2), (dx, dy) in offsets.items():
        if o1 in pos:
            x, y = pos[o1]
            pos[o2] = x + dx, y + dy

    for m, a, b in inbetween:
        if a in pos and b in pos:
            (x1, y1), (x2, y2) = pos[a], pos[b]
            pos[m] = (x1 + x2) // 2, (y1 + y2) // 2
        if m in pos and a in pos:
            (x1, y1), (x2, y2) = pos[a], pos[m]
            pos[b] = 2 * x2 - x1, 2 * y2 - y1
        if m in pos and b in pos:
            (x1, y1), (x2, y2) = pos[b], pos[m]
            pos[a] = 2 * x2 - x1, 2 * y2 - y1

print(pos["SHOVEL"])
print(pos["X"])
