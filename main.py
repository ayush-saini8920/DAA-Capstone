
from sorting import merge_sort
from knapsack import knapsack
from dijkstra import dijkstra, get_path
from tsp import nearest_neighbor


# Sample parcel information
parcels = [
    {"id": "P1", "customer": "Asha", "destination": "B",
     "weight": 3, "priority": 8, "deadline": "2026-12-02"},

    {"id": "P2", "customer": "Rahul", "destination": "C",
     "weight": 4, "priority": 10, "deadline": "2026-11-29"},

    {"id": "P3", "customer": "Neha", "destination": "D",
     "weight": 2, "priority": 5, "deadline": "2026-12-04"},

    {"id": "P4", "customer": "Arjun", "destination": "E",
     "weight": 5, "priority": 12, "deadline": "2026-11-30"},

    {"id": "P5", "customer": "Priya", "destination": "B",
     "weight": 1, "priority": 4, "deadline": "2026-12-01"}
]

capacity = 10
depot = "A"

# Delivery location graph
graph = {
    "A": {"B": 4, "C": 2, "D": 7},
    "B": {"A": 4, "C": 1, "D": 5, "E": 7},
    "C": {"A": 2, "B": 1, "D": 3, "E": 6},
    "D": {"A": 7, "B": 5, "C": 3, "E": 2},
    "E": {"B": 7, "C": 6, "D": 2}
}


def main():

    print("=" * 65)
    print("                  MINI COURIER PLANNER")
    print("             COURIER MANAGEMENT SYSTEM")
    print("=" * 65)

    # 1. Parcel sorting
    print("\n1. PARCEL SORTING USING MERGE SORT")
    print("-" * 65)

    ordered = merge_sort(parcels.copy())

    for p in ordered:
        print(
            f"Parcel: {p['id']} | Customer: {p['customer']} | "
            f"Deadline: {p['deadline']} | Weight: {p['weight']} kg"
        )

    # 2. Knapsack parcel selection
    print("\n2. OPTIMAL PARCEL SELECTION USING 0/1 KNAPSACK")
    print("-" * 65)

    chosen, value = knapsack(ordered, capacity)

    print("Vehicle Capacity:", capacity, "kg")
    print("\nSelected Parcels:")

    for p in chosen:
        print(
            f"Parcel: {p['id']} | Customer: {p['customer']} | "
            f"Destination: {p['destination']} | "
            f"Weight: {p['weight']} kg | Priority: {p['priority']}"
        )

    total_weight = sum(p["weight"] for p in chosen)

    print("\nTotal Selected Weight:", total_weight, "kg")
    print("Remaining Capacity:", capacity - total_weight, "kg")
    print("Total Priority:", value)

    # 3. Dijkstra shortest paths
    print("\n3. SHORTEST PATH USING DIJKSTRA ALGORITHM")
    print("-" * 65)

    distances, previous = dijkstra(graph, depot)

    print("Starting Depot:", depot)

    for node in graph:
        if node != depot:
            path = get_path(previous, depot, node)

            print(
                f"{depot} to {node} | "
                f"Path: {' -> '.join(path)} | "
                f"Distance: {distances[node]} km"
            )

    # 4. Nearest Neighbour TSP
    print("\n4. DELIVERY ROUTE USING NEAREST NEIGHBOUR")
    print("-" * 65)

    all_distances = {
        u: dijkstra(graph, u)[0] for u in graph
    }

    locations = [
        depot
    ] + sorted(
        set(p["destination"] for p in chosen) - {depot}
    )

    matrix = {
        u: {
            v: all_distances[u][v]
            for v in locations
        }
        for u in locations
    }

    route, length = nearest_neighbor(matrix, depot)

    print("Delivery Locations:", locations)
    print("Starting Point:", depot)
    print("Final Delivery Route:", " -> ".join(route))
    print("Total Route Distance:", length, "km")

    # Final summary
    print("\n" + "=" * 65)
    print("                 PROJECT EXECUTION SUMMARY")
    print("=" * 65)

    print("Total Parcels Available:", len(parcels))
    print("Parcels Selected:", len(chosen))
    print("Vehicle Capacity:", capacity, "kg")
    print("Used Capacity:", total_weight, "kg")
    print("Total Priority:", value)
    print("Total Delivery Distance:", length, "km")

    print("\nMini Courier Planner executed successfully!")
    print("=" * 65)


if __name__ == "__main__":
    main()
