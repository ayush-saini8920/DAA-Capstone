# Merge Sort: order parcels by earliest deadline.
def merge(left, right):
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i]["deadline"] <= right[j]["deadline"]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:]); result.extend(right[j:])
    return result

def merge_sort(parcels):
    if len(parcels) <= 1:
        return parcels
    mid = len(parcels) // 2
    return merge(merge_sort(parcels[:mid]), merge_sort(parcels[mid:]))
