# Part 1
import pathlib

p_input = """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359"""

p_input = pathlib.Path(__file__).with_suffix(".txt").read_text()

acc = 2026

for p in [p.removeprefix("acc = ") for p in p_input.splitlines()]:
    acc = eval(p + ("if" in p) * " else acc")
print(acc)
