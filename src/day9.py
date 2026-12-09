import sys

source = "../inputs/day9.txt"
with open(source) as f:
    grid = [list(l.strip()) for l in f.readlines()]


def print_cost(grid):
    base_cost = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13,
        '.': 0,
        '#': 0
    }
    total_cost = 0
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            pos_factor = y + 1000 * x + 1
            cost = pos_factor * base_cost[grid[y][x]]
            total_cost += cost
    return total_cost


def loop_length(grid, y, x):
    """
    Starting at y, x, find the length of the loop that grid[y][x] is part of, or -1 if the loop is not finished yet or illegal
    """
    loop_length = 1
    # original and previous coordinates
    o_x, o_y = x, y
    p_x, p_y = x, y
    while True:
        nbrs = None

        if grid[y][x] == '|':
            nbrs = {(y+1,x), (y-1, x)}
        elif grid[y][x] == '-':
            nbrs = {(y, x+1), (y, x-1)}
        elif grid[y][x] == 'F':
            nbrs = {(y, x+1), (y+1, x)}
        elif grid[y][x] == '7':
            nbrs = {(y, x - 1), (y + 1, x)}
        elif grid[y][x] == 'L':
            nbrs = {(y, x+1), (y-1, x)}
        elif grid[y][x] == 'J':
            nbrs = {(y, x-1), (y-1, x)}
        elif grid[y][x] == '.':
            return -1
        elif grid[y][x] == '#':
            return -1

        if (p_y, p_x) in nbrs:
            nbrs = nbrs - {(p_y, p_x)}
        nbr = nbrs.pop()

        if nbr == (o_y, o_x):
            return loop_length

        p_x, p_y = x, y
        y, x = nbr
        loop_length += 1

def pretty_print_grid(grid):
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            print(grid[y][x], end="")
        print()

def potential_tiles(grid, y, x):
    """
    Returns a list of shapes this position can have in the current grid
    """
    # there are three options for a neighbor:
    # - A forced connection (left of 7 etc)
    # - A forced not-connection (edge of board or right of 7, etc)
    # - unknown neighbor
    # these will be a 1, -1, 0 respectively
    if y - 1 < 0:
        top = -1
    elif grid[y - 1][x] == '-' or grid[y - 1][x] == 'L' or grid[y - 1][x] == 'J' or grid[y - 1][x] == '#':
        top = -1
    elif grid[y - 1][x] == '|' or grid[y - 1][x] == 'F' or grid[y - 1][x] == '7':
        top = 1
    else:
        top = 0

    if y + 1 >= len(grid):
        bottom = -1
    elif grid[y + 1][x] == '-' or grid[y + 1][x] == 'F' or grid[y + 1][x] == '7' or grid[y + 1][x] == '#':
        bottom = -1
    elif grid[y + 1][x] == '|' or grid[y + 1][x] == 'L' or grid[y + 1][x] == 'J':
        bottom = 1
    else:
        bottom = 0

    if x - 1 < 0:
        left = -1
    elif grid[y][x - 1] == '|' or grid[y][x - 1] == '7' or grid[y][x - 1] == 'J' or grid[y][x - 1] == '#':
        left = -1
    elif grid[y][x - 1] == '-' or grid[y][x - 1] == 'L' or grid[y][x - 1] == 'F':
        left = 1
    else:
        left = 0

    if x + 1 >= len(grid[y]):
        right = -1
    elif grid[y][x + 1] == '|' or grid[y][x + 1] == 'F' or grid[y][x + 1] == 'L' or grid[y][x + 1] == '#':
        right = -1
    elif grid[y][x + 1] == '-' or grid[y][x + 1] == '7' or grid[y][x + 1] == 'J':
        right = 1
    else:
        right = 0

    options = {'|','-','F','7','L','J'}

    if top == -1:
        options = options - {'|', 'L', 'J'}
    elif top == 1:
        options = options & {'|', 'L', 'J'}
    if bottom == -1:
        options = options - {'|', 'F', '7'}
    elif bottom == 1:
        options = options & {'|', 'F', '7'}
    if left == -1:
        options = options - {'-', '7', 'J'}
    elif left == 1:
        options = options & {'-', '7', 'J'}
    if right == -1:
        options = options - {'-', 'F', 'L'}
    elif right == 1:
        options = options & {'-', 'F', 'L'}
    return options

progress = True
while progress:
    progress = False
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] != '.':
                continue
            options = potential_tiles(grid, y, x)
            if len(options) == 1:
                progress = True
                grid[y][x] = options.pop()

print("part 1: ", print_cost(grid))
pretty_print_grid(grid)

# do the same but with backtracking
def solve(grid, valid_loop_length) -> tuple[list[list[int]], bool]:
    # find the first .
    to_handle = (-1, -1)
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] == '.':
                to_handle = (y, x)
                break
        if to_handle != (-1, -1):
            break

    # the whole grid is filled
    if to_handle == (-1, -1):
        return grid, True

    options = potential_tiles(grid, *to_handle)
    if len(options) == 0:
        # no valid option
        return grid, False
    else:
        # try all the options
        for option in options:
            grid[to_handle[0]][to_handle[1]] = option

            potential_loop_length = loop_length(grid, to_handle[0], to_handle[1])
            if potential_loop_length > 0 and potential_loop_length < valid_loop_length:
                # this made a loop that is too small, so rever the change and try the next option
                grid[to_handle[0]][to_handle[1]] = '.'
                continue

            # solve with this option
            if solve(grid, valid_loop_length)[1]:
                return grid, True

            # if that didn't solve the grid, revert the change and try the next option
            grid[to_handle[0]][to_handle[1]] = '.'
    # we could not find an option for this grid, it is unsolvable
    return grid, False

blockers = sum(row.count("#") for row in grid)
valid_loop_length = sum(len(row) for row in grid) - blockers

import sys
sys.setrecursionlimit(valid_loop_length)

import time
start = time.perf_counter()
grid = solve(grid, valid_loop_length)[0]
elapsed = time.perf_counter() - start
pretty_print_grid(grid)
print(f'solve took {elapsed:.3f}s')
print("part 2: ", print_cost(grid))
