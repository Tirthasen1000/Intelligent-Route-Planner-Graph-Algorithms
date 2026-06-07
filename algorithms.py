import heapq
from collections import deque


def bfs(graph, start):
    visited = set()
    queue = deque([start])

    traversal = []

    while queue:
        node = queue.popleft()

        if node not in visited:
            visited.add(node)
            traversal.append(node)

            for neighbor, _ in graph[node]:
                queue.append(neighbor)

    return traversal


def dfs(graph, start):
    visited = set()
    traversal = []

    def helper(node):
        visited.add(node)
        traversal.append(node)

        for neighbor, _ in graph[node]:
            if neighbor not in visited:
                helper(neighbor)

    helper(start)

    return traversal


def dijkstra(graph, start, end):

    distances = {
        node: float("inf")
        for node in graph
    }

    previous = {
        node: None
        for node in graph
    }

    distances[start] = 0

    pq = [(0, start)]

    while pq:

        current_distance, current_node = heapq.heappop(pq)

        if current_node == end:
            break

        for neighbor, weight in graph[current_node]:

            distance = current_distance + weight

            if distance < distances[neighbor]:

                distances[neighbor] = distance
                previous[neighbor] = current_node

                heapq.heappush(
                    pq,
                    (distance, neighbor)
                )

    path = []

    node = end

    while node:
        path.append(node)
        node = previous[node]

    path.reverse()

    return path, distances[end]