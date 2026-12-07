source = "../inputs/day7.txt"
with open(source) as f:
    instructions = [l.strip() for l in f.readlines()]
instruction_lines = [line.split(" is ") for line in instructions]
instructions = {}
for instruction in instruction_lines:
    if instruction[0] not in instructions.keys():
        instructions[instruction[0]] = [instruction[1]]
    else:
        instructions[instruction[0]].append(instruction[1])


database = {}

def find_location(instructions, place):
    global database
    if place in database.keys():
        return database[place]
    instruction = instructions[place][0]
    if instruction[:2] == "at":
        # direct location
        x, y = instruction[3:].split(",")
        database[place] = (int(x), int(y))
        return int(x), int(y)
    elif "from" in instruction:
        # distance from another location
        displacement, location = instruction.split(" from ")
        dx, dy = displacement.split(",")
        x, y = find_location(instructions, location)
        database[place] = (int(dx) + x, int(dy) + y)
        return int(dx) + x, int(dy) + y
    elif "between" in instruction:
        instruction = instruction[8:]  # remove the "between "
        a, b = instruction.split(" and ")
        x1, y1 = find_location(instructions, a)
        x2, y2 = find_location(instructions, b)
        database[place] = (x1 + x2) // 2, (y1 + y2) // 2
        return (x1 + x2) // 2, (y1 + y2) // 2
    assert False

print("part 1: ", find_location(instructions, "SHOVEL"))

# for part 2, just solve the system of equations
from z3 import Real, Solver, sat
xs, ys = {}, {}

def symbol(s):
    if s not in xs:
        xs[s], ys[s] = Real(f"{s}_x"), Real(f"{s}_y")
    return xs[s], ys[s]

solver = Solver()
for place, instruction in instruction_lines:
    px, py = symbol(place)
    if instruction[:2] == "at":
        a, b = instruction[3:].split(",")
        solver.add(px == int(a), py == int(b))
    elif " from " in instruction:
        displ, source = instruction.split(" from ")
        dx, dy = displ.split(",")
        sx, sy = symbol(source)
        solver.add(px == sx + int(dx), py == sy + int(dy))
    elif "between" in instruction:
        instruction = instruction[8:]  # remove the "between "
        a, b = instruction.split(" and ")
        sxa, sya = symbol(a)
        sxb, syb = symbol(b)
        solver.add(2*px == sxa + sxb, 2*py == sya + syb)

assert solver.check() == sat
solution = solver.model()
print("part 2: ", (solution[xs["X"]], solution[ys["X"]]))





