
import matplotlib.pyplot as plt
import networkx as nx
from pathlib import Path
import csv

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "data" / "locations.csv"
SCREENSHOT_DIR = BASE_DIR / "screenshots"
SCREENSHOT_DIR.mkdir(exist_ok=True)


def load_graph_data():
    graph = nx.Graph()

    with open(DATA_FILE, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            source = row["from"].strip()
            destination = row["to"].strip()
            distance = float(row["distance"])

            graph.add_edge(
                source,
                destination,
                weight=distance
            )

    return graph


def visualize_route():
    graph = load_graph_data()

    # Shortest route using NetworkX
    route = nx.approximation.traveling_salesman_problem(
        graph,
        cycle=True,
        weight="weight"
    )

    # Calculate total route distance
    total_distance = sum(
        graph[u][v]["weight"]
        for u, v in zip(route, route[1:])
    )

    positions = nx.spring_layout(graph, seed=42)

    plt.figure(figsize=(10, 7))

    # Draw locations and connections
    nx.draw_networkx_nodes(
        graph, positions,
        node_size=1800
    )

    nx.draw_networkx_labels(
        graph, positions,
        font_size=11,
        font_weight="bold"
    )

    nx.draw_networkx_edges(
        graph, positions,
        width=2
    )

    # Show distance on every connection
    edge_labels = nx.get_edge_attributes(graph, "weight")
    nx.draw_networkx_edge_labels(
        graph, positions,
        edge_labels=edge_labels
    )

    # Highlight optimized route
    route_edges = list(zip(route, route[1:]))

    nx.draw_networkx_edges(
        graph,
        positions,
        edgelist=route_edges,
        edge_color="red",
        width=3
    )

    plt.title(
        f"Smart Courier - Route Visualization\n"
        f"Total Route Distance: {total_distance:.1f} km"
    )

    plt.axis("off")
    plt.tight_layout()

    output_file = SCREENSHOT_DIR / "route_visualization.png"
    plt.savefig(output_file, dpi=300)
    plt.show()

    print("Optimized Route:", " -> ".join(route))
    print("Total Distance:", total_distance, "km")
    print("Graph saved at:", output_file)


if __name__ == "__main__":
    visualize_route()
