
import csv
import time
from pathlib import Path


# Load parcel data
def load_parcels():

    file_path = Path(__file__).parent / "data" / "parcels.csv"

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        parcels = []

        for row in reader:
            cleaned = {
                key.strip().lower(): value.strip()
                for key, value in row.items()
                if key is not None
            }
            parcels.append(cleaned)

        return parcels


# 0/1 Knapsack using Dynamic Programming
def knapsack(parcels, capacity):

    n = len(parcels)

    # DP table
    dp = [[0 for _ in range(capacity + 1)]
          for _ in range(n + 1)]

    # Fill DP table
    for i in range(1, n + 1):

        weight = int(parcels[i - 1]["weight"])
        value = int(parcels[i - 1]["value"])

        for w in range(capacity + 1):

            if weight <= w:

                dp[i][w] = max(
                    value + dp[i - 1][w - weight],
                    dp[i - 1][w]
                )

            else:
                dp[i][w] = dp[i - 1][w]

    # Find selected parcels
    selected = []
    w = capacity

    for i in range(n, 0, -1):

        if dp[i][w] != dp[i - 1][w]:

            selected.append(parcels[i - 1])
            w -= int(parcels[i - 1]["weight"])

    selected.reverse()

    return selected, dp, dp[n][capacity]


# Main execution
if __name__ == "__main__":

    parcels = load_parcels()

    BOX_CAPACITY = 10

    start = time.perf_counter()

    selected, dp_table, max_value = knapsack(
        parcels, BOX_CAPACITY
    )

    end = time.perf_counter()

    print("\n========== SMART COURIER SYSTEM ==========")

    print("\nOPTIMAL PACKING PLAN")

    total_weight = 0

    for parcel in selected:

        print(
            f"{parcel['parcel_id']} | "
            f"Weight: {parcel['weight']} kg | "
            f"Value: {parcel['value']}"
        )

        total_weight += int(parcel["weight"])

    print("\nBox Capacity:", BOX_CAPACITY, "kg")
    print("Total Weight:", total_weight, "kg")
    print("Maximum Total Value:", max_value)

    print("\nDP TABLE:")

    for row in dp_table:
        print(row)

    print(
        "\nExecution Time:",
        round((end - start) * 1000, 6),
        "ms"
    )

    print("\nKnapsack Completed Successfully!")
