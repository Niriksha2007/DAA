
import time

from graph import load_graph, dijkstra, get_path


# Calculate shortest distances between all locations
def calculate_all_pairs(graph):

    all_distances = {}
    all_paths = {}

    for source in graph:

        distances, previous = dijkstra(graph, source)

        all_distances[source] = distances
        all_paths[source] = {}

        for destination in graph:

            all_paths[source][destination] = get_path(
                previous, destination
            )

    return all_distances, all_paths


# Nearest Neighbor TSP Approximation
def nearest_neighbor(graph, start):

    all_distances, all_paths = calculate_all_pairs(graph)

    unvisited = set(graph.keys())
    unvisited.remove(start)

    route = [start]
    total_distance = 0
    current = start

    while unvisited:

        next_node = min(
            unvisited,
            key=lambda node: all_distances[current][node]
        )

        distance = all_distances[current][next_node]

        total_distance += distance
        route.append(next_node)

        unvisited.remove(next_node)
        current = next_node

    # Return to warehouse
    return_distance = all_distances[current][start]

    total_distance += return_distance
    route.append(start)

    return route, total_distance, all_distances, all_paths


# Main execution
if __name__ == "__main__":

    graph = load_graph()

    start_node = "Warehouse"

    start_time = time.perf_counter()

    route, distance, all_distances, all_paths = nearest_neighbor(
        graph, start_node
    )

    end_time = time.perf_counter()

    print("\n========== SMART COURIER SYSTEM ==========")

    print("\nOPTIMIZED DELIVERY ROUTE\n")

    print(" -> ".join(route))

    print("\nROUTE DETAILS:\n")

    for i in range(len(route) - 1):

        source = route[i]
        destination = route[i + 1]

        leg_path = all_paths[source][destination]

        leg_distance = all_distances[source][destination]

        print(
            f"{source} -> {destination} | "
            f"Distance: {leg_distance} km"
        )

        print("Shortest path:", " -> ".join(leg_path))

    print("\nTotal Delivery Distance:", distance, "km")

    print(
        "Execution Time:",
        round((end_time - start_time) * 1000, 6),
        "ms"
    )

    print("\nNearest Neighbor TSP Completed Successfully!")
