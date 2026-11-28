
from sorting import merge_sort

print("=" * 60)
print("             MINI COURIER PLANNER")
print("                MERGE SORT TESTING")
print("=" * 60)

# Test Case 1: Normal parcel deadlines
print("\nTEST CASE 1: Sorting parcel deadlines")

items = [
    {"id": "P1", "deadline": "2026-12-15"},
    {"id": "P2", "deadline": "2026-11-10"},
    {"id": "P3", "deadline": "2026-12-20"},
    {"id": "P4", "deadline": "2026-11-12"}
]

print("\nOriginal Parcel Data:")
for item in items:
    print(f"Parcel {item['id']} - Deadline: {item['deadline']}")

result = merge_sort(items)

print("\nSorted Parcel Data:")
for item in result:
    print(f"Parcel {item['id']} - Deadline: {item['deadline']}")

assert [x["deadline"] for x in result] == sorted(
    x["deadline"] for x in items
)
print("\nRESULT: PASSED")


# Test Case 2: Already sorted data
print("\nTEST CASE 2: Already sorted deadlines")

items2 = [
    {"id": "P1", "deadline": "2026-11-10"},
    {"id": "P2", "deadline": "2026-11-12"},
    {"id": "P3", "deadline": "2026-11-15"}
]

result2 = merge_sort(items2)

assert [x["deadline"] for x in result2] == sorted(
    x["deadline"] for x in items2
)
print("Already sorted data checked successfully.")
print("RESULT: PASSED")


# Test Case 3: Reverse sorted data
print("\nTEST CASE 3: Reverse sorted deadlines")

items3 = [
    {"id": "P1", "deadline": "2026-12-20"},
    {"id": "P2", "deadline": "2026-12-15"},
    {"id": "P3", "deadline": "2026-11-10"}
]

result3 = merge_sort(items3)

print("Sorted order:")
for item in result3:
    print(f"{item['id']} - {item['deadline']}")

assert [x["deadline"] for x in result3] == sorted(
    x["deadline"] for x in items3
)
print("RESULT: PASSED")


# Test Case 4: Empty list
print("\nTEST CASE 4: Empty parcel list")

result4 = merge_sort([])
assert result4 == []
print("Empty list handled correctly.")
print("RESULT: PASSED")


print("\n" + "=" * 60)
print("       ALL MERGE SORT TESTS COMPLETED SUCCESSFULLY")
print("=" * 60)
