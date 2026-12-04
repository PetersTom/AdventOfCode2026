source = "../inputs/day3.txt"
with open(source) as f:
    grid = [list(line.strip()) for line in f.readlines()]


def check_square(x, y, size, grid):
    if size <= 0:
        return False
    if x + size > len(grid[0]) or y + size > len(grid):
        return False
    positions = [
        (x, y),
        (x + size - 1, y),
        (x, y + size - 1),
        (x + size - 1, y + size - 1)
    ]
    return all(grid[y][x] == '#' for x, y in positions)

def check_all_squares(x, y, grid):
    y_size = len(grid) - y
    x_size = len(grid[0]) - x
    max_square_size = min(y_size, x_size)
    squares = 0
    for i in range(2, max_square_size + 1):
        if check_square(x, y, i, grid):
            squares += 1
    return squares

total_squares = 0
for y in range(len(grid)):
    for x in range(len(grid[0])):
        total_squares += check_all_squares(x, y, grid)
print("part 1: ", total_squares)