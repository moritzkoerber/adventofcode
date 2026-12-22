# Part 1
import pathlib
import re

p_input = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""

p_input = pathlib.Path(__file__).with_suffix(".txt").read_text()

locations = dict(p.split(" is ") for p in p_input.splitlines())


def lookup(target: str) -> tuple[int, int]:
    line = locations[target]
    if match := re.search(r"at (\d+),(\d+)", line):
        return int(match[1]), int(match[2])
    if match := re.search(r"([+-]\d+),([+-]\d+).*?([A-Z]+)", line):
        x, y = lookup(match[3])
        dx, dy = int(match[1]), int(match[2])
        return x + dx, y + dy
    if match := re.search(r"between ([A-Z]+) and ([A-Z]+)", line):
        (x1, y1), (x2, y2) = lookup(match[1]), lookup(match[2])
        return (x1 + x2) // 2, (y1 + y2) // 2

    raise ValueError(f"No matching instruction found {line}")


print(lookup("SHOVEL"))
