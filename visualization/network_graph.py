
import networkx as nx
import matplotlib.pyplot as plt
import ipaddress
import os


def show_network_graph(hops, destination, latencies):

    # Create directed graph
    G = nx.DiGraph()

    # Add starting computer
    G.add_node("Your PC", type="Start")

    previous_node = "Your PC"

    # Add network hops
    for hop_number, ip in hops:

        node_name = f"Hop {hop_number}\n{ip}"

        # Detect IP type
        address = ipaddress.ip_address(ip)

        if address.is_global:
            node_type = "Public"
        else:
            node_type = "Private"

        G.add_node(node_name, type=node_type)

        G.add_edge(previous_node, node_name)

        previous_node = node_name

    # Add destination
    destination_node = f"Destination\n{destination}"

    G.add_node(destination_node, type="Destination")

    G.add_edge(previous_node, destination_node)

    # Assign node colors
    colors = []

    for node in G.nodes:

        node_type = G.nodes[node]["type"]

        if node_type == "Start":
            colors.append("green")

        elif node_type == "Destination":
            colors.append("red")

        elif node_type == "Private":
            colors.append("orange")

        else:
            colors.append("skyblue")

    # Create left-to-right positions
    pos = {
        node: (index, 0)
        for index, node in enumerate(G.nodes)
    }

    # Create figure
    plt.figure(figsize=(16, 7))

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_color=colors,
        node_size=3500,
        font_size=9,
        font_weight="bold",
        arrows=True,
        arrowsize=25,
        edge_color="gray",
        width=2
    )

    plt.title(
        "NETWORK PATH VISUALIZER",
        fontsize=18,
        fontweight="bold"
    )

    plt.axis("off")
    plt.tight_layout()

    # Save graph in results folder
    project_folder = os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )

    results_folder = os.path.join(
        project_folder,
        "results"
    )

    os.makedirs(results_folder, exist_ok=True)

    output_file = os.path.join(
        results_folder,
        "network_path.png"
    )

    plt.savefig(
        output_file,
        dpi=300,
        bbox_inches="tight"
    )

    print(f"\nGraph saved successfully: {output_file}")

    plt.show()

