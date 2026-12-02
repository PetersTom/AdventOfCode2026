source = "../inputs/day2.txt"
with open(source) as f:
    program = f.read().strip()

map = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
reverse_map = {0: 'r', 1: 'o', 2: 'y', 3: 'g', 4: 'b', 5: 'v'}

def steps(program):
    total_steps = 0
    previous = 0
    for c in program:
        steps = map[c] - previous
        if steps <= 0:
            steps += 6
        total_steps += steps
        previous = map[c]
    return total_steps

print("part 1: ", steps(program))

def get_next_best_marker(current: int, counts) -> str:
    while reverse_map[current] not in counts:
        current = (current - 1) % 6
    return reverse_map[current]

# part 2
def optimal_program(program):
    counts = {c: program.count(c) for c in map.keys() if program.count(c) > 0}

    current = 0
    while len(counts) > 0:
        next_marker = get_next_best_marker(current, counts)
        amount = counts.pop(next_marker)
        for i in range(amount):
             yield next_marker


print("part 2: ", steps(optimal_program(program)))