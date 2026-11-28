
import random
import time
import csv
from pathlib import Path

from sorting import merge_sort
from knapsack import knapsack
from dijkstra import dijkstra
from tsp import nearest_neighbor


# Measure execution time in milliseconds
def timed(fn, *args):
    start = time.perf_counter()
    fn(*args)
    end = time.perf_counter()
    return (end - start) * 1000


# Generate sample parcel data
def make_data(n):
    random.seed(n)

    return [
        {
            "id": str(i),
            "weight": random.randint(1, 10),
            "priority": random.randint(1, 20),
            "deadline": f"2026-12-{random.randint(1, 28):02d}"
        }
        for i in range(n)
    ]


# Generate delivery graph for Dijkstra
def make_graph(n):
    graph = {i: {} for i in range(n)}

    for i in range(n - 1):
        graph[i][i + 1] = 2
        graph[i + 1][i] = 2

    for i in range(n - 2):
        graph[i][i + 2] = 5
        graph[i + 2][i] = 5

    return graph


# Generate distance matrix for TSP
def make_distance_matrix(n):
    random.seed(n + 1000)

    matrix = {i: {} for i in range(n)}

    for i in range(n):
        for j in range(n):
            if i == j:
                matrix[i][j] = 0
            elif j in matrix[i]:
                continue
            else:
                distance = random.randint(1, 20)
                matrix[i][j] = distance
                matrix[j][i] = distance

    return matrix


print("=" * 85)
print("                         MINI COURIER PLANNER")
print("                       PERFORMANCE TESTING")
print("=" * 85)

print("\nAlgorithms Tested:")
print("1. Merge Sort")
print("2. 0/1 Knapsack Dynamic Programming")
print("3. Dijkstra Shortest Path")
print("4. Nearest Neighbour TSP")

print("\nTesting different input sizes...")
print("-" * 85)

rows = []

print(
    f"{'Size':<10}"
    f"{'Merge Sort':<18}"
    f"{'Knapsack DP':<18}"
    f"{'Dijkstra':<18}"
    f"{'TSP':<18}"
)

print("-" * 85)

for n in [10, 30, 60, 100]:

    data = make_data(n)
    graph = make_graph(n)
    matrix = make_distance_matrix(n)

    # Measure execution time of each algorithm
    merge_time = timed(merge_sort, data.copy())
    knapsack_time = timed(knapsack, data, 30)
    dijkstra_time = timed(dijkstra, graph, 0)
    tsp_time = timed(nearest_neighbor, matrix, 0)

    row = {
        "input_size": n,
        "merge_sort_ms": merge_time,
        "knapsack_ms": knapsack_time,
        "dijkstra_ms": dijkstra_time,
        "tsp_ms": tsp_time
    }

    rows.append(row)

    print(
        f"{n:<10}"
        f"{merge_time:<18.4f}"
        f"{knapsack_time:<18.4f}"
        f"{dijkstra_time:<18.4f}"
        f"{tsp_time:<18.4f}"
    )


# Calculate average execution times
print("\n" + "=" * 85)
print("                    PERFORMANCE SUMMARY")
print("=" * 85)

algorithms = [
    ("Merge Sort", "merge_sort_ms"),
    ("Knapsack DP", "knapsack_ms"),
    ("Dijkstra", "dijkstra_ms"),
    ("Nearest Neighbour TSP", "tsp_ms")
]

for name, key in algorithms:
    average = sum(row[key] for row in rows) / len(rows)
    print(f"{name:<25} Average Time: {average:.4f} ms")


# Save results in CSV file
output_folder = Path(__file__).parent / "data"
output_folder.mkdir(exist_ok=True)

output_file = output_folder / "runtime_results.csv"

with open(output_file, "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=rows[0].keys()
    )
    writer.writeheader()
    writer.writerows(rows)


print("\nPerformance results saved successfully!")
print("File:", output_file)

print("\n" + "=" * 85)
print("             ALL PERFORMANCE TESTS COMPLETED")
print("=" * 85)
