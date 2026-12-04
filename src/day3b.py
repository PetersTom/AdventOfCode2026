source = "../inputs/day3.txt"
with open(source) as f:
    grid = [list(line.strip()) for line in f.readlines()]

def check_square(pos_1, pos_2, grid):
    x1, y1 = pos_1
    x2, y2 = pos_2
    if x1 > x2 or y1 > y2:
        return False
    if x1 == x2 and y1 == y2:
        return False
    dx = x2 - x1
    dy = y2 - y1

    positions = [
        (x1, y1),
        (x2, y2),
        (x1 - dy, y1 + dx),
        (x2 - dy, y2 + dx)
    ]

    for x, y in positions:
        if y >= len(grid) or x >= len(grid[0]) or y < 0 or x < 0:
            return False
        elif grid[y][x] != '#':
                return False
    return True


total_squares = 0
for y in range(len(grid)):
    for x in range(len(grid[0])):
        pos_1 = (x, y)
        for y_2 in range(y, len(grid)):
            for x_2 in range(x + 1, len(grid[0])):
                pos_2 = (x_2, y_2)
                if grid[y][x] == '#' and grid[y_2][x_2] == '#' and pos_1 != pos_2:
                    if check_square(pos_1, pos_2, grid):
                        total_squares += 1

print("part 2: ", total_squares)