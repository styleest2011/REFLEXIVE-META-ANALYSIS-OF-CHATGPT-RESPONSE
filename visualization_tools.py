"""
Utility functions for figure generation in the Reflexive Meta-Analysis project.
Author: [Abiodun Esther]
Date: 2025
"""

import matplotlib.pyplot as plt
import networkx as nx

def layered_taxonomy(domains):
    """Draws a layered circular taxonomy diagram."""
    G = nx.DiGraph()
    for d in domains:
        G.add_node(d)
    for i in range(len(domains) - 1):
        G.add_edge(domains[i], domains[i + 1])
    
    pos = nx.circular_layout(G)
    plt.figure(figsize=(8,8))
    nx.draw(G, pos, with_labels=True, node_size=3500, node_color="skyblue",
            font_size=10, font_weight="bold", edge_color="gray", linewidths=1)
    plt.title("Layered Circular Taxonomy of ChatGPT Challenges")
    plt.tight_layout()
    plt.savefig("../figures/taxonomy_diagram.png", dpi=600)
    print("✅ Taxonomy visualization saved to figures/")

# Example usage:
# layered_taxonomy(["Security", "Ethical Alignment", "Interpretability",
#                   "Human–AI Interaction", "Information Accuracy", "Transparency", "Generalization"])
