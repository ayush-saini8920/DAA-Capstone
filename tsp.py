# Nearest Neighbor approximation for a delivery tour.
def nearest_neighbor(distance_matrix, start):
    unvisited = set(distance_matrix)
    unvisited.remove(start)
    route, total, current = [start], 0, start
    while unvisited:
        nxt = min(unvisited, key=lambda v: distance_matrix[current][v])
        total += distance_matrix[current][nxt]
        route.append(nxt); unvisited.remove(nxt); current = nxt
    total += distance_matrix[current][start]
    route.append(start)
    return route, total
