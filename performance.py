
import time
import random
from pathlib import Path

import matplotlib.pyplot as plt

from sorting import merge_sort, load_parcels
from graph import dijkstra, load_graph


# Project folders
BASE_DIR = Path(__file__).parent
SCREENSHOT_DIR = BASE_DIR / "screenshots"
SCREENSHOT_DIR.mkdir(exist_ok=True)


# 1. Merge Sort Performance
def measure_sorting_time():

    print("\n--- MERGE SORT PERFORMANCE ---")

    parcels = load_parcels()

    start = time.perf_counter()
    sorted_parcels = merge_sort(parcels)
    end = time.perf_counter()

    execution_time = (end - start) * 1000

    print("Number of parcels:", len(parcels))
    print("Execution time:", round(execution_time, 4), "ms")

    for parcel in sorted_parcels:
        print(parcel["parcel_id"])


# 2. Dijkstra Performance
def measure_graph_time():

    print("\n--- DIJKSTRA PERFORMANCE ---")

    graph = load_graph()

    start = time.perf_counter()
    distances, previous = dijkstra(graph, "Warehouse")
    end = time.perf_counter()

    execution_time = (end - start) * 1000

    print("Number of locations:", len(graph))
    print("Execution time:", round(execution_time, 4), "ms")

    for location, distance in distances.items():
        print(f"{location}: {distance} km")


# 3. Simple Merge Sort for Integer Data
def simple_merge_sort(arr):

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = simple_merge_sort(arr[:mid])
    right = simple_merge_sort(arr[mid:])

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# 4. Compare Sorting Algorithms
def compare_sorting_algorithms():

    print("\n--- SORTING ALGORITHM COMPARISON ---")

    sizes = [100, 500, 1000, 2000, 5000]

    merge_times = []
    builtin_times = []

    for size in sizes:

        data = [
            random.randint(1, 10000)
            for _ in range(size)
        ]

        # Merge Sort
        start = time.perf_counter()
        simple_merge_sort(data.copy())
        end = time.perf_counter()

        merge_time = (end - start) * 1000
        merge_times.append(merge_time)

        # Python Built-in Sort
        start = time.perf_counter()
        sorted(data.copy())
        end = time.perf_counter()

        builtin_time = (end - start) * 1000
        builtin_times.append(builtin_time)

        print(f"\nDataset Size: {size}")
        print(f"Merge Sort: {merge_time:.4f} ms")
        print(f"Built-in Sort: {builtin_time:.4f} ms")

    # Create Performance Graph
    plt.figure(figsize=(10, 6))

    plt.plot(
        sizes,
        merge_times,
        marker="o",
        label="Merge Sort"
    )

    plt.plot(
        sizes,
        builtin_times,
        marker="s",
        label="Python Built-in Sort"
    )

    plt.title("Sorting Algorithm Performance Comparison")
    plt.xlabel("Dataset Size")
    plt.ylabel("Execution Time (ms)")

    plt.legend()
    plt.grid(True)

    plt.tight_layout()

    graph_path = SCREENSHOT_DIR / "performance_comparison.png"

    plt.savefig(graph_path, dpi=300)
    plt.close()

    print("\nPerformance graph saved at:")
    print(graph_path)


# 5. Main Program
if __name__ == "__main__":

    print("\n====================================")
    print(" SMART COURIER SYSTEM")
    print(" PERFORMANCE ANALYSIS")
    print("====================================")

    measure_sorting_time()

    measure_graph_time()

    compare_sorting_algorithms()

    print("\n====================================")
    print(" PERFORMANCE TESTING COMPLETED!")
    print("====================================")
