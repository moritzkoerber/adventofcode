# Part 1 + 2
import pathlib

p_input = pathlib.Path(__file__).with_suffix(".txt").read_text()

buttons = [b.strip("[]") for b in p_input.split()]


def press(curr: str, button: str) -> str:
    if button.isdigit():
        new = bool(int(curr)) * curr + button
    elif "*" in button:
        new = str(eval(f"{curr}{button}"))
    elif "/" in button:
        new = str(eval(f"{curr}{button}".replace("/", "//")))
    elif "-" in button:
        f, *_, t = button
        new = curr.replace(f, t)
    elif "o" in button:
        new = oct(int(curr))[2:]
    elif "b" in button:
        new = curr[:-1] or "0"
    if len(new) > 4:
        return curr
    return new


for part in range(3), range(9999):
    seen, current = set(), set("0")

    for _ in part:
        current = {
            press(state, button) for state in current for button in buttons
        } - seen
        if not current:
            break
        seen |= current

    print(sum(map(int, seen)))
