# Part 1 + 2
import math
import pathlib
from collections import Counter

p_input = pathlib.Path(__file__).with_suffix(".txt").read_text().splitlines()
counts = Counter(map(int, p_input))
sorted_nums, _ = zip(*counts.most_common())

print(math.prod(sorted_nums[:3]))
print(math.prod(sorted_nums[-3:]))
