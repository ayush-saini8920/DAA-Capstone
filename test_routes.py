
from dijkstra import dijkstra, get_path
from tsp import nearest_neighbor

print("=" * 70)
print("                    MINI COURIER PLANNER")
print("                 ROUTE AND GRAPH TESTING")
print("=" * 70)

# TEST CASE 1: DIJKSTRA SHORTEST PATH
print("\nTEST CASE 1: DIJKSTRA SHORTEST PATH")

g = {
    "A": {"B": 4, "C": 2},
    "B": {"A": 4, "C": 1, "D": 5},
    "C": {"A": 2, "B": 1, "D": 3},
    "D": {"B": 5, "C": 3}
}

print("\nDelivery Graph:")
for location, connections in g.items():
    print(location, ":", connections)

print("\nStarting Location: A")

d, p = dijkstra(g, "A")

print("\nShortest Distances from A:")
for location in sorted(d):
    path = get_path(p, "A", location)
    print(
        f"A to {location} | "
        f"Distance: {d[location]} km | "
        f"Path: {' -> '.join(path)}"
    )

assert d["D"] == 5
assert get_path(p, "A", "D") == ["A", "C", "D"]

print("\nDijkstra Algorithm: PASSED")


# TEST CASE 2: NEAREST NEIGHBOUR TSP
print("\nTEST CASE 2: DELIVERY ROUTE PLANNING")

m = {
    "A": {"A": 0, "B": 4, "C": 2},
    "B": {"A": 4, "B": 0, "C": 1},
    "C": {"A": 2, "B": 1, "C": 0}
}

print("\nDistance Matrix:")
for location, distances in m.items():
    print(location, ":", distances)

r, l = nearest_neighbor(m, "A")

print("\nStarting Point: A")
print("Generated Delivery Route:", " -> ".join(r))
print("Total Route Distance:", l, "km")

assert r[0] == "A"
assert r[-1] == "A"
assert set(r[:-1]) == {"A", "B", "C"}

print("Nearest Neighbour Algorithm: PASSED")


# TEST CASE 3: ROUTE VALIDATION
print("\nTEST CASE 3: ROUTE VALIDATION")

print("Checking starting location...")
assert r[0] == "A"
print("Starting location is correct.")

print("Checking return to delivery office...")
assert r[-1] == "A"
print("Route successfully returns to the starting location.")

print("Checking all delivery locations...")
assert set(r[:-1]) == {"A", "B", "C"}
print("All delivery locations are visited.")

print("Route Validation: PASSED")


# FINAL RESULT
print("\n" + "=" * 70)
print("             ALL ROUTE TESTS COMPLETED SUCCESSFULLY")
print("=" * 70)
