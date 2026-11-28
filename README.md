# Mini-Courier Planner


## Algorithms
- Merge Sort: orders parcels by earliest deadline.
- 0/1 Knapsack DP: maximizes parcel priority within vehicle capacity.
- Dijkstra: finds shortest paths in a non-negative weighted graph.
- Nearest Neighbor TSP: creates an approximate delivery tour.
- Performance testing: measures selected algorithms for input sizes 10, 30, 60 and 100.

## Run on macOS
Open Terminal in this folder:
```bash
python3 --version
python3 main.py
python3 test_sorting.py
python3 test_knapsack.py
python3 test_routes.py
python3 performance.py
```
No external packages are needed to run the program and tests.

## Files
- main.py: integrated application
- sorting.py, knapsack.py, dijkstra.py, tsp.py: algorithm implementations
- performance.py: runtime measurement
- test_*.py: simple tests
- data/: sample CSV datasets and measured runtime CSV
- charts/: runtime comparison chart
- Capstone_Report.docx: editable report template

## Important
This is an educational prototype using sample data, not a live courier system. Runtime values depend on the computer. Rerun performance.py on your own computer. Add your own terminal screenshots to screenshots/ and fill in your details in the report before submission.
