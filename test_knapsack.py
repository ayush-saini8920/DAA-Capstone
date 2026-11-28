
from knapsack import knapsack

print("=" * 65)
print("                  MINI COURIER PLANNER")
print("                    KNAPSACK TESTING")
print("=" * 65)

# Test Case 1: Normal parcel selection
print("\nTEST CASE 1: Selecting parcels within vehicle capacity")

items = [
    {"id": "P1", "weight": 3, "priority": 8},
    {"id": "P2", "weight": 4, "priority": 10},
    {"id": "P3", "weight": 2, "priority": 5},
    {"id": "P4", "weight": 5, "priority": 12},
    {"id": "P5", "weight": 1, "priority": 4}
]

capacity = 10

print("\nAvailable Parcels:")
for item in items:
    print(
        f"Parcel {item['id']} | "
        f"Weight: {item['weight']} kg | "
        f"Priority: {item['priority']}"
    )

print("\nVehicle Capacity:", capacity, "kg")

selected, value = knapsack(items, capacity)

total_weight = sum(x["weight"] for x in selected)

print("\nSelected Parcels:")
for item in selected:
    print(
        f"Parcel {item['id']} | "
        f"Weight: {item['weight']} kg | "
        f"Priority: {item['priority']}"
    )

print("\nTotal Selected Weight:", total_weight, "kg")
print("Total Priority:", value)

assert total_weight <= capacity
assert value == 27

print("RESULT: PASSED")


# Test Case 2: Small vehicle capacity
print("\nTEST CASE 2: Testing smaller vehicle capacity")

small_capacity = 3
selected2, value2 = knapsack(items, small_capacity)

weight2 = sum(x["weight"] for x in selected2)

print("Vehicle Capacity:", small_capacity, "kg")
print("Selected Parcels:", [x["id"] for x in selected2])
print("Total Weight:", weight2, "kg")
print("Total Priority:", value2)

assert weight2 <= small_capacity
print("RESULT: PASSED")


# Test Case 3: Empty parcel list
print("\nTEST CASE 3: Testing empty parcel list")

selected3, value3 = knapsack([], 10)

print("Selected Parcels:", selected3)
print("Total Priority:", value3)

assert selected3 == []
assert value3 == 0

print("RESULT: PASSED")


# Test Case 4: Zero vehicle capacity
print("\nTEST CASE 4: Testing zero vehicle capacity")

selected4, value4 = knapsack(items, 0)

print("Vehicle Capacity: 0 kg")
print("Selected Parcels:", selected4)
print("Total Priority:", value4)

assert selected4 == []
assert value4 == 0

print("RESULT: PASSED")


print("\n" + "=" * 65)
print("          ALL KNAPSACK TESTS COMPLETED SUCCESSFULLY")
print("=" * 65)
