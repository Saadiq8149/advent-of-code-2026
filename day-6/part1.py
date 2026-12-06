from collections import defaultdict, deque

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

for node in adj:
    if len({distances[corner][node] for corner in corners}) == 1:
        print(node)
