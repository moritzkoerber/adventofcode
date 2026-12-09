# Part 1
import pathlib

p_input = pathlib.Path(__file__).with_suffix(".txt").read_text().strip()
sequence = "roygbv"

print(
    sum(
        (sequence.find(n) - sequence.find(current)) % len(sequence) or len(sequence)
        for current, n in zip("r" + p_input, p_input)
    )
)

# Part 2
new = "".join([p_input.count(l) * l for l in "rvbgyo"])

print(
    sum(
        (sequence.find(n) - sequence.find(current)) % len(sequence) or len(sequence)
        for current, n in zip("r" + new, new)
    )
)
