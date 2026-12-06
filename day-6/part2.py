from collections import defaultdict, deque
from math import isqrt

with open("input.txt") as f:
    adj = defaultdict(list)
    lines = [line.strip("\n") for line in f]
    for line in lines:
        a, b = line.split("-")
        b = b.split(",")
        for x in b:
            adj[a].append(x)
            adj[x].append(a)

    corners = [x for x in adj if len(adj[x]) == 2]


def bfs(adj, start, distances):
    queue = deque([start])
    distances[start] = 0

    while queue:
        node = queue.popleft()

        for neighbor in adj[node]:
            if neighbor not in distances:
                distances[neighbor] = distances[node] + 1
                queue.append(neighbor)


distances = {}

for corner in corners:
    distances[corner] = {}
    bfs(adj, corner, distances[corner])


# 1 - 47, 30
# 2 - 29, 59
# 3 - 56, 35

n = isqrt(len(adj))


def get_coordinates(id, c1, c2):
    d1 = distances[c1][id]
    d2 = distances[c2][id]

    x = (d1 - d2 + n - 1) // 2
    y = d1 - x

    return x, y


for c1 in corners:
    for c2 in corners:
        if distances[c1][c2] != n - 1:
            continue

        x1, y1 = get_coordinates("1", c1, c2)
        x2, y2 = get_coordinates("2", c1, c2)
        x3, y3 = get_coordinates("3", c1, c2)

        shift_x = 47 - x1
        shift_y = 30 - y1

        x2 += shift_x
        y2 += shift_y

        x3 += shift_x
        y3 += shift_y

        if x2 == 29 and y2 == 59 and x3 == 56 and y3 == 35:
            x, y = get_coordinates("2026", c1, c2)

            x += shift_x
            y += shift_y

            print(x, y)
