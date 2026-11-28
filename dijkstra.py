# Dijkstra shortest paths for non-negative edge weights.
def dijkstra(graph, start):
    dist = {v: float("inf") for v in graph}
    previous = {v: None for v in graph}
    unvisited = set(graph)
    dist[start] = 0
    while unvisited:
        current = min(unvisited, key=lambda v: dist[v])
        if dist[current] == float("inf"):
            break
        unvisited.remove(current)
        for neighbor, weight in graph[current].items():
            new_dist = dist[current] + weight
            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                previous[neighbor] = current
    return dist, previous

def get_path(previous, start, end):
    path, current = [], end
    while current is not None:
        path.append(current)
        current = previous[current]
    path.reverse()
    return path if path and path[0] == start else []
