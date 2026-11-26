
import csv
import heapq
import time
from pathlib import Path


# Create graph from CSV
def load_graph():

    file_path = Path(__file__).parent / "data" / "locations.csv"

    graph = {}

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:

        reader = csv.DictReader(file)

        for row in reader:

            source = row["from"].strip()
            destination = row["to"].strip()
            distance = float(row["distance"])

            if distance < 0:
                raise ValueError("Negative distances are not allowed")

            graph.setdefault(source, [])
            graph.setdefault(destination, [])

            graph[source].append((destination, distance))
            graph[destination].append((source, distance))

    return graph


# Dijkstra's Shortest Path Algorithm
def dijkstra(graph, start):

    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}

    distances[start] = 0

    priority_queue = [(0, start)]

    while priority_queue:

        current_distance, current_node = heapq.heappop(priority_queue)

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node]:

            new_distance = current_distance + weight

            if new_distance < distances[neighbor]:

                distances[neighbor] = new_distance
                previous[neighbor] = current_node

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbor)
                )

    return distances, previous


# Reconstruct shortest path
def get_path(previous, destination):

    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = previous[current]

    return path[::-1]


# Main execution
if __name__ == "__main__":

    graph = load_graph()

    start_node = "Warehouse"

    start_time = time.perf_counter()

    distances, previous = dijkstra(graph, start_node)

    end_time = time.perf_counter()

    print("\n========== SMART COURIER SYSTEM ==========")

    print("\nDIJKSTRA SHORTEST PATH RESULTS\n")

    for destination in sorted(graph):

        if destination == start_node:
            continue

        path = get_path(previous, destination)

        print(
            f"Destination: {destination} | "
            f"Shortest Distance: {distances[destination]} km"
        )

        print("Route:", " -> ".join(path))
        print()

    print(
        "Execution Time:",
        round((end_time - start_time) * 1000, 6),
        "ms"
    )

    print("\nDijkstra Algorithm Completed Successfully!")
