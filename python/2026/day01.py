import math
import pathlib
from collections import Counter

c = [
    e[0]
    for e in Counter(
        map(int, pathlib.Path("day01.txt").read_text().splitlines())
    ).most_common()
]

print(math.prod(c[:3]))
print(math.prod(c[-3:]))
