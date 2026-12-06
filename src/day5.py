import re
from itertools import product

source = "../inputs/day5.txt"
with open(source) as f:
    btns = f.read().strip().split(" ")


def apply_button(btn: str, i: int) -> int:
    """
    :param btn: the button str with the []
    :param i: number to modify
    :return: modified number
    """
    btn = btn[1:-1]  # remove the brackets
    if re.match(r'^[0-9]+$', btn):
        # normal integer
        return int(str(i) + btn)
    elif re.match(r'^\*[0-9]+$', btn):
        # multiply
        return i * int(btn[1:])
    elif re.match(r'^/[0-9]+$', btn):
        # divide
        return i // int(btn[1:])
    elif re.match(r'^[0-9]+->[0-9]+$', btn):
        # replace
        start, target = btn.split('->')
        new_i = ""
        for c in str(i):
            if c == start:
                new_i += target
            else:
                new_i += c
        return int(new_i)
    elif btn == 'oct':
        # convert to octal
        return int(oct(i)[2:])  # remove the 0o prefix
    elif btn == 'bksp':
        # backspace
        return int(str(i)[:-1]) if len(str(i)) > 1 else 0
    else:
        raise ValueError(f"Unknown button: {btn}")


button_combinations = product(btns, repeat=3)
numbers = set()
for combi in button_combinations:
    number = 0
    for btn in combi:
        number = apply_button(btn, number)
    if number > 0:
        print(combi, number)
        numbers.add(number)
print("part 1: ", sum(numbers))


# part 2, bfs/dfs over the numbers, order of expansion doesn't matter
queue = {0}
visited = set()
while len(queue) > 0:
    current = queue.pop()
    visited.add(current)
    for btn in btns:
        new_number = apply_button(btn, current)
        if new_number > 9999:
            continue
        if new_number not in visited and new_number not in queue:
            queue.add(new_number)
print("part 2: ", sum(visited))