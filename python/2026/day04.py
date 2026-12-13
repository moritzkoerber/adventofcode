import pathlib

p_input = pathlib.Path(__file__).with_suffix(".txt").read_text().splitlines()


def find_instruction(word: str) -> int:
    for i in range(1, len(word)):
        if all(len(set(word[start::i]) - {"?"}) <= 1 for start in range(i)):
            return i
    return len(word)


print(sum(map(find_instruction, p_input)))

# Part 2
print(find_instruction("".join(p_input)))
