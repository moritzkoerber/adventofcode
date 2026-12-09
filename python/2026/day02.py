import pathlib

p_input = pathlib.Path("day02.txt").read_text().strip()
sequence = "roygbv"

print(
    sum(
        (sequence.find(n) - sequence.find(current)) % len(sequence)
        if current != n
        else len(sequence)
        for current, n in zip("r" + p_input, p_input)
    )
)

new = "".join([p_input.count(l) * l for l in "rvbgyo"])

print(
    sum(
        (sequence.find(n) - sequence.find(current)) % len(sequence)
        if current != n
        else len(sequence)
        for current, n in zip("r" + new, new)
    )
)
