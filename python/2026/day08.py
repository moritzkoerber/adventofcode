# Part 1 + 2
import math
import pathlib

p_input = pathlib.Path(__file__).with_suffix(".txt").read_text()

seed, start, pw_length = dict(
    [line.split(": ") for line in p_input.splitlines()]
).values()

start, l, pw_length = int(start) - 1, len(seed), int(pw_length)


def get_source_index(idx: int, l: int) -> int:
    while idx >= l:
        idx -= l
        n = (1 + math.isqrt(1 + 8 * (idx))) // 2
        offset = idx - (n - 1) * n // 2
        idx = 2 * n - 2 - offset
    return idx


for s in start, start + 10**14:
    print("".join(seed[get_source_index(idx, l)] for idx in range(s, s + pw_length)))
