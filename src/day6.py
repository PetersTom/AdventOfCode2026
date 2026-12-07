import math

source = "../inputs/day6.txt"
with open(source) as f:
    connections = [l.strip() for l in f.readlines()]

edges = {}
for connection in connections:
    s, vs = connection.split("-")
    vs = vs.split(",")
    for v in vs:
        if s not in edges:
            edges[s] = []
        if v not in edges:
            edges[v] = []
        edges[s].append(v)
        edges[v].append(s)


# size of the grid should be exactly an integer
grid_size = math.sqrt(len(edges))

# find the corners of the grid, which are the nodes with only 2 edges
corners = [k for k, v in edges.items() if len(v) == 2]

def bfs(start, edges):
    dist = {start: 0}
    queue = [start]
    while queue:
        node = queue.pop(0)
        for e in edges[node]:
            if e not in dist.keys() and e not in queue:
                dist[e] = dist[node] + 1
                queue.append(e)
    return dist

middle_candidates_1 = {k for k, v in bfs(corners[0], edges).items() if v == grid_size - 1}
middle_candidates_2 = {k for k, v in bfs(corners[1], edges).items() if v == grid_size - 1}
middle_candidates_3 = {k for k, v in bfs(corners[2], edges).items() if v == grid_size - 1}
middle_candidates_4 = {k for k, v in bfs(corners[3], edges).items() if v == grid_size - 1}

middle = set.intersection(middle_candidates_1, middle_candidates_2, middle_candidates_3, middle_candidates_4)

print("part 1: ", middle)

# two corners on the same side
dists_1 = bfs(corners[3], edges)
dists_2 = bfs(corners[1], edges)

# after testing, the corners 0 and 1 are opposite and 2 and 3 are opposite
# print(dists_1[corners[0]])

def coords(node):
    """
    dist_1 = x + y
    dist_2 = (grid_size - x) + y
    solving for x and y gives:
    """
    node = str(node)
    y = (dists_2[node] - grid_size + dists_1[node]) // 2
    x = dists_1[node] - y
    return x, y

print(coords(1))
print(coords(2))
print(coords(1)[0] - coords(2)[0], coords(1)[1] - coords(2)[1])  # the difference between 1 and 2 should be 18, -29
print(coords(1)[0] - coords(3)[0], coords(1)[1] - coords(3)[1])  # should be -9, -5

diff_x = 47 - coords(1)[0]
diff_y = 30 - coords(1)[1]
light_to_check = 2026
print("part 2: ", coords(light_to_check)[0] + diff_x, coords(light_to_check)[1] + diff_y)