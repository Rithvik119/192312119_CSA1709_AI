import heapq

graph = {
    "A": {"B": 1, "C": 3},
    "B": {"D": 3, "E": 5},
    "C": {"D": 1},
    "D": {"G": 3},
    "E": {"G": 2},
    "G": {}
}

# Estimated remaining cost from each node to goal G
heuristic = {"A": 4, "B": 4, "C": 2, "D": 1, "E": 1, "G": 0}

def astar(start, goal):
    # Heap entries: (f_score, g_score, node, path)
    heap = [(heuristic[start], 0, start, [start])]
    best_g = {start: 0}

    while heap:
        f_score, g_score, node, path = heapq.heappop(heap)

        if node == goal:
            return path, g_score

        if g_score > best_g.get(node, float("inf")):
            continue

        for neighbor, edge_cost in graph[node].items():
            new_g = g_score + edge_cost

            if new_g < best_g.get(neighbor, float("inf")):
                best_g[neighbor] = new_g
                new_f = new_g + heuristic[neighbor]
                heapq.heappush(
                    heap, (new_f, new_g, neighbor, path + [neighbor])
                )

    return None, float("inf")

path, cost = astar("A", "G")
print("Path:", " -> ".join(path) if path else "No path found")
print("Total cost:", cost)
