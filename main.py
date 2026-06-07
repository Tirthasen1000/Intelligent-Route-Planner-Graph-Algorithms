from graph import Graph
from algorithms import bfs, dfs, dijkstra
from route_summary import generate_route_summary
from visualization import visualize_graph
import os


def create_city_map():
    city = Graph()

    # Sample City Map
    city.add_edge("A", "B", 4)
    city.add_edge("A", "C", 2)
    city.add_edge("B", "D", 5)
    city.add_edge("C", "D", 8)
    city.add_edge("C", "E", 10)
    city.add_edge("D", "E", 2)
    city.add_edge("D", "F", 6)
    city.add_edge("E", "F", 3)

    return city


def main():
    city = create_city_map()

    print("\n" + "=" * 50)
    print("    INTELLIGENT ROUTE PLANNER")
    print("=" * 50)

    print("\nAvailable Locations:")
    print(", ".join(city.graph.keys()))

    source = input("\nEnter Source Location: ").strip().upper()
    destination = input("Enter Destination Location: ").strip().upper()

    if source not in city.graph:
        print(f"\n❌ Error: '{source}' is not a valid location.")
        return

    if destination not in city.graph:
        print(f"\n❌ Error: '{destination}' is not a valid location.")
        return

    # BFS
    bfs_result = bfs(city.graph, source)

    # DFS
    dfs_result = dfs(city.graph, source)

    # Shortest Path
    path, distance = dijkstra(
        city.graph,
        source,
        destination
    )

    print("\n" + "=" * 50)
    print("GRAPH TRAVERSAL RESULTS")
    print("=" * 50)

    print("\nBFS Traversal:")
    print(" -> ".join(bfs_result))

    print("\nDFS Traversal:")
    print(" -> ".join(dfs_result))

    print("\n" + "=" * 50)
    print("SHORTEST ROUTE")
    print("=" * 50)

    print("\nRoute:")
    print(" -> ".join(path))

    print(f"\nTotal Distance: {distance} km")

    summary = generate_route_summary(
        source,
        destination,
        path,
        distance
    )

    print(summary)

    # Create outputs folder if not present
    os.makedirs("outputs", exist_ok=True)

    with open(
        "outputs/route_report.txt",
        "w",
        encoding="utf-8"
    ) as file:
        file.write(summary)

    print("\n✅ Route report saved to:")
    print("outputs/route_report.txt")

    print("\nOpening graph visualization...")
    visualize_graph(city.graph)


if __name__ == "__main__":
    main()