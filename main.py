
import streamlit as st
import pandas as pd
import time
import matplotlib.pyplot as plt
import networkx as nx

from sorting import load_parcels, merge_sort
from knapsack import knapsack
from graph import load_graph, dijkstra, get_path
from route_optimizer import nearest_neighbor


# PAGE CONFIGURATION
st.set_page_config(
    page_title="Smart Courier System",
    page_icon="📦",
    layout="wide"
)

st.title("📦 Smart Courier Delivery & Route Optimization System")
st.write("DAA Capstone Project")
st.divider()


# LOAD DATA
parcels = load_parcels()
df = pd.DataFrame(parcels)


# SIDEBAR
st.sidebar.title("Navigation")

menu = st.sidebar.radio(
    "Select Module",
    [
        "Dashboard",
        "Parcel Sorting",
        "Knapsack Optimization",
        "Shortest Path",
        "Route Optimization",
        "Route Visualization"
    ]
)


# 1. DASHBOARD

# 1. DASHBOARD
if menu == "Dashboard":

    st.header("📊 Project Dashboard")
    st.write("Smart Courier System - Delivery Analytics")

    # TOP METRICS
    col1, col2, col3, col4 = st.columns(4)

    total_parcels = len(parcels)

    high_priority = sum(
        1 for p in parcels if p["priority"] == "High"
    )

    total_weight = sum(
        int(p["weight"]) for p in parcels
    )

    total_value = sum(
        int(p["value"]) for p in parcels
    )

    col1.metric("📦 Total Parcels", total_parcels)
    col2.metric("🔴 High Priority", high_priority)
    col3.metric("⚖️ Total Weight", f"{total_weight} kg")
    col4.metric("💰 Total Parcel Value", total_value)

    st.divider()

    # PARCEL PRIORITY CHART
    st.subheader("📌 Parcel Priority Analysis")

    priority_counts = (
        df["priority"].value_counts()
        .reindex(["High", "Medium", "Low"], fill_value=0)
    )

    col1, col2 = st.columns(2)

    with col1:

        fig, ax = plt.subplots(figsize=(6, 4))

        ax.pie(
            priority_counts.values,
            labels=priority_counts.index,
            autopct="%1.1f%%",
            startangle=90
        )

        ax.set_title("Parcel Priority Distribution")

        st.pyplot(fig)
        plt.close(fig)

    # PARCEL WEIGHT CHART
    with col2:

        weight_data = df[["parcel_id", "weight"]].copy()

        weight_data["weight"] = pd.to_numeric(
            weight_data["weight"]
        )

        st.bar_chart(
            weight_data.set_index("parcel_id"),
            y="weight"
        )

        st.caption("Parcel Weight Comparison (kg)")

    st.divider()

    # DELIVERY LOCATION ANALYSIS
    st.subheader("📍 Delivery Location Analysis")

    location_counts = (
        df["destination"]
        .value_counts()
        .reset_index()
    )

    location_counts.columns = [
        "Location",
        "Parcel Count"
    ]

    st.bar_chart(
        location_counts.set_index("Location")
    )

    st.divider()

    # PARCEL DETAILS
    st.subheader("📋 Complete Parcel Details")

    st.dataframe(
        df,
        use_container_width=True
    )



# 2. PARCEL SORTING
elif menu == "Parcel Sorting":

    st.header("Merge Sort - Parcel Sorting")

    if st.button("Sort Parcels"):

        start = time.perf_counter()

        sorted_parcels = merge_sort(parcels)

        end = time.perf_counter()

        st.success("Parcels sorted successfully!")

        st.dataframe(
            pd.DataFrame(sorted_parcels),
            use_container_width=True
        )

        st.metric(
            "Execution Time",
            f"{(end - start) * 1000:.4f} ms"
        )


# 3. KNAPSACK OPTIMIZATION
elif menu == "Knapsack Optimization":

    st.header("0/1 Knapsack - Parcel Selection")

    capacity = st.number_input(
        "Enter Vehicle Capacity",
        min_value=1,
        value=10
    )

    if st.button("Optimize Parcel Selection"):

        result = knapsack(parcels, capacity)

        selected = result[0]

        total_weight = sum(
            int(parcel["weight"]) for parcel in selected
        )

        total_value = sum(
            int(parcel["value"]) for parcel in selected
        )

        st.success("Optimal parcel selection completed!")

        st.subheader("Selected Parcels")

        if selected:
            st.dataframe(
                pd.DataFrame(selected),
                use_container_width=True
            )
        else:
            st.warning("No parcels selected.")

        col1, col2 = st.columns(2)

        col1.metric("Total Weight", total_weight)
        col2.metric("Total Parcel Value", total_value)


# 4. SHORTEST PATH
elif menu == "Shortest Path":

    st.header("Dijkstra - Shortest Path")

    graph = load_graph()

    locations = list(graph.keys())

    source = st.selectbox(
        "Select Starting Location",
        locations
    )

    if st.button("Find Shortest Paths"):

        distances, previous = dijkstra(graph, source)

        result = []

        for destination, distance in distances.items():

            path = get_path(previous, destination)

            result.append({
                "Destination": destination,
                "Distance (km)": distance,
                "Path": " -> ".join(path)
            })

        st.success("Shortest paths calculated successfully!")

        st.dataframe(
            pd.DataFrame(result),
            use_container_width=True
        )


# 5. ROUTE OPTIMIZATION
elif menu == "Route Optimization":

    st.header("Nearest Neighbor - TSP Route Optimization")

    graph = load_graph()

    locations = list(graph.keys())

    start_location = st.selectbox(
        "Select Starting Location",
        locations,
        index=locations.index("Warehouse")
        if "Warehouse" in locations else 0
    )

    if st.button("Optimize Delivery Route"):

        start = time.perf_counter()

        route, distance, all_distances, all_paths = (
            nearest_neighbor(graph, start_location)
        )

        end = time.perf_counter()

        st.success("Delivery route optimized successfully!")

        st.subheader("Optimized Route")

        st.write(" ➡️ ".join(route))

        st.metric(
            "Total Delivery Distance",
            f"{distance} km"
        )

        st.metric(
            "Execution Time",
            f"{(end - start) * 1000:.4f} ms"
        )

        st.subheader("Route Details")

        route_details = []

        for i in range(len(route) - 1):

            source = route[i]
            destination = route[i + 1]

            route_details.append({
                "From": source,
                "To": destination,
                "Distance (km)": all_distances[source][destination],
                "Shortest Path": " -> ".join(
                    all_paths[source][destination]
                )
            })

        st.dataframe(
            pd.DataFrame(route_details),
            use_container_width=True
        )


# 6. ROUTE VISUALIZATION
elif menu == "Route Visualization":

    st.header("🚚 Smart Courier - Route Visualization")

    locations_graph = load_graph()

    graph = nx.Graph()

    # Convert adjacency list into NetworkX graph
    for source, neighbors in locations_graph.items():

        for neighbor in neighbors:

            destination = neighbor[0]
            distance = neighbor[1]

            graph.add_edge(
                source,
                destination,
                weight=distance
            )

    locations = list(locations_graph.keys())

    start_location = st.selectbox(
        "Select Starting Location",
        locations,
        index=locations.index("Warehouse")
        if "Warehouse" in locations else 0
    )

    if st.button("Generate Route Visualization"):

        route, distance, all_distances, all_paths = (
            nearest_neighbor(locations_graph, start_location)
        )

        positions = nx.spring_layout(
            graph,
            seed=42
        )

        fig, ax = plt.subplots(figsize=(10, 7))

        # Draw locations
        nx.draw_networkx_nodes(
            graph,
            positions,
            node_size=1800,
            ax=ax
        )

        # Draw labels
        nx.draw_networkx_labels(
            graph,
            positions,
            font_size=11,
            font_weight="bold",
            ax=ax
        )

        # Draw connections
        nx.draw_networkx_edges(
            graph,
            positions,
            width=2,
            edge_color="gray",
            ax=ax
        )

        # Show distances
        edge_labels = nx.get_edge_attributes(
            graph,
            "weight"
        )

        nx.draw_networkx_edge_labels(
            graph,
            positions,
            edge_labels=edge_labels,
            ax=ax
        )

        # Highlight optimized route
        route_edges = []

        for i in range(len(route) - 1):

            source = route[i]
            destination = route[i + 1]

            path = all_paths[source][destination]

            for j in range(len(path) - 1):

                route_edges.append(
                    (path[j], path[j + 1])
                )

        nx.draw_networkx_edges(
            graph,
            positions,
            edgelist=route_edges,
            edge_color="red",
            width=3,
            ax=ax
        )

        ax.set_title(
            f"Optimized Delivery Route - {distance} km"
        )

        ax.axis("off")

        st.pyplot(fig)

        plt.close(fig)

        st.success("Route visualization generated successfully!")

        st.subheader("Optimized Delivery Route")

        st.write(" ➡️ ".join(route))

        st.metric(
            "Total Route Distance",
            f"{distance} km"
        )


# FOOTER
st.divider()

st.caption(
    "Smart Courier System | DAA Capstone Project"
)
