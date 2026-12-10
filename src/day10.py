import heapq

source = "../inputs/day10.txt"
with open(source) as f:
    grids = [g for g in f.read().split("\n\n")]

grids = [[list(line.strip()) for line in grid.strip().split("\n")] for grid in grids]

def pretty_print(grid):
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            print(grid[y][x], end='')
        print()

def pretty_print_at_position(grid, robots):
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] != "@" and (y, x) not in robots:
                print(grid[y][x], end='')
            elif (y, x) in robots:
                print("@", end='')
            else:
                print(".", end='')
        print()

def nbrs(grid, y, x):
    if y - 1 >= 0:
        yield y - 1, x
    if y + 1 < len(grid):
        yield y + 1, x
    if x - 1 >= 0:
        yield y, x - 1
    if x + 1 < len(grid[0]):
        yield y, x + 1


def bfs(grid, y, x):
    queue = [(y, x)]
    visited = set()
    oy, ox = y, x

    dists = {
        (y, x): 0
    }

    while len(queue) > 0:
        v = queue.pop(0)
        visited.add(v)
        y, x = v
        for nbr in nbrs(grid, y, x):
            if nbr in visited:
                continue
            dists[nbr] = dists[v] + 1
            ny, nx = nbr
            if grid[ny][nx] == "#":
                continue
            if grid[ny][nx] == "@":
                print(f"From {oy, ox} found another robot at {ny, nx}")
                assert False
            if grid[ny][nx] == "S":
                return dists[nbr]
            queue.append(nbr)
    # no shelter found
    return -1

# find robots in a grid
def find_robots(grid):
    robots = []
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] == "@":
                robots.append((y, x))
    return robots

total = 1
for grid in grids:
    grid_total = 0
    robots = find_robots(grid)
    for robot in robots:
        dist = bfs(grid, *robot)
        grid_total += dist
    total *= grid_total

print("part 1: ", total)


def nbrs_all_robots(grid, robots):
    all_y = [r[0] for r in robots]
    all_x = [r[1] for r in robots]

    if all(y - 1 >= 0 for y in all_y):
        # we can move them all up one
        new_locations = []
        for r in robots:
            if grid[r[0] - 1][r[1]] != "#":
                new_locations.append((r[0] - 1, r[1]))
            else:
                new_locations.append((r[0], r[1]))
        yield tuple(new_locations)
    if all(y + 1 < len(grid) for y in all_y):
        new_locations = []
        for r in robots:
            if grid[r[0] + 1][r[1]] != "#":
                new_locations.append((r[0] + 1, r[1]))
            else:
                new_locations.append((r[0], r[1]))
        yield tuple(new_locations)
    if all(x - 1 >= 0 for x in all_x):
        new_locations = []
        for r in robots:
            if grid[r[0]][r[1] - 1] != "#":
                new_locations.append((r[0], r[1] - 1))
            else:
                new_locations.append((r[0], r[1]))
        yield tuple(new_locations)
    if all(x + 1 < len(grid[0]) for x in all_x):
        new_locations = []
        for r in robots:
            if grid[r[0]][r[1] + 1] != "#":
                new_locations.append((r[0], r[1] + 1))
            else:
                new_locations.append((r[0], r[1]))
        yield tuple(new_locations)


def path(parents, v):
    path = []
    while v is not None:
        path.insert(0, v)
        v = parents[v]
    return path


def find_targets(grid):
    targets = []
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] == "S":
                targets.append((y, x))
    return targets


def dist_from_target(targets, robots):
    return int(max(min(abs(ty - y) + abs(tx - x) for ty, tx in targets) for y, x in robots))

def a_star_together(grid, initial_robots):
    # initial robots needs to be a tuple of the robot positions (y, x)
    targets = find_targets(grid)
    initial_dist = dist_from_target(targets, initial_robots)
    queue = []
    heapq.heappush(queue, (initial_dist, initial_robots))
    visited = set()
    dists = {
        initial_robots: 0
    }
    parents = {
        initial_robots: None
    }

    while len(queue) > 0:
        _, v = heapq.heappop(queue)
        if v in visited:
            continue
        visited.add(v)
        # check if we are done
        if all(grid[y][x] == "S" for y, x in v):
            return dists[v]

        for nbr in nbrs_all_robots(grid, v):
            if nbr in visited:
                continue
            if nbr not in dists or dists[v] + 1 < dists[nbr]:
                dists[nbr] = dists[v] + 1
                parents[nbr] = v
                heapq.heappush(queue, (dists[nbr] + dist_from_target(targets, nbr), nbr))
    # no solution found
    return -1

total = 1
for grid in grids:
    grid_total = 0
    robots = tuple(find_robots(grid))
    dist = a_star_together(grid, robots)
    print(dist)
    total *= dist

print("part 2: ", total)