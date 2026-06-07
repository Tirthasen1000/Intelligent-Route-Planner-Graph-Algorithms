import networkx as nx
import matplotlib.pyplot as plt


def visualize_graph(graph):

    G = nx.Graph()

    for node in graph:
        for neighbor, weight in graph[node]:
            G.add_edge(
                node,
                neighbor,
                weight=weight
            )

    pos = nx.spring_layout(G)

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_size=2500
    )

    labels = nx.get_edge_attributes(
        G,
        "weight"
    )

    nx.draw_networkx_edge_labels(
        G,
        pos,
        edge_labels=labels
    )

    plt.title(
        "Intelligent Route Planner"
    )

    plt.show()