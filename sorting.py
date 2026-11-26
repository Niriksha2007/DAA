
import csv
import time
from pathlib import Path


# Priority ranking
PRIORITY_RANK = {
    "High": 1,
    "Medium": 2,
    "Low": 3
}


# Merge Sort Algorithm
def merge_sort(parcels):

    if len(parcels) <= 1:
        return parcels

    mid = len(parcels) // 2

    left = merge_sort(parcels[:mid])
    right = merge_sort(parcels[mid:])

    return merge(left, right)


# Merge two sorted lists
def merge(left, right):

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):

        key_left = (
            int(left[i]["deadline"]),
            PRIORITY_RANK[left[i]["priority"]]
        )

        key_right = (
            int(right[j]["deadline"]),
            PRIORITY_RANK[right[j]["priority"]]
        )

        if key_left <= key_right:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# Read parcel data from CSV
def load_parcels():

    file_path = Path(__file__).parent / "data" / "parcels.csv"

    with open(file_path, "r", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)


# Main execution
if __name__ == "__main__":

    parcels = load_parcels()

    start_time = time.perf_counter()

    sorted_parcels = merge_sort(parcels)

    end_time = time.perf_counter()

    print("\n========== SMART COURIER SYSTEM ==========")
    print("\nPARCELS SORTED BY DEADLINE AND PRIORITY\n")

    for parcel in sorted_parcels:

        print(
            f"Parcel: {parcel['parcel_id']} | "
            f"Destination: {parcel['destination']} | "
            f"Deadline: {parcel['deadline']} hours | "
            f"Priority: {parcel['priority']}"
        )

    print("\nExecution Time:",
          round((end_time - start_time) * 1000, 6), "ms")

    print("\nMerge Sort Completed Successfully!")
