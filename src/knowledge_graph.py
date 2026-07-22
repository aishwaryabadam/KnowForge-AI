"""
NetworkX Knowledge Graph Construction and Visualization
Links Documents, Equipment Tags, Personnel, Sub-components, and Regulatory Standards.
"""
import os
import glob
import networkx as nx
import matplotlib.pyplot as plt
from typing import Dict, List, Optional
from src.parsers import parse_document
from src.entity_extractor import extract_entities_from_text

def build_knowledge_graph(api_key: Optional[str] = None) -> nx.Graph:
    """
    Build NetworkX Graph connecting documents to extracted entities across the plant.
    """
    G = nx.Graph()
    raw_files = glob.glob("data/raw/*") + glob.glob("data/regulations/*")

    for file_path in raw_files:
        if file_path.endswith(".txt") and os.path.exists(file_path.replace(".txt", ".pdf")):
            continue

        doc_info = parse_document(file_path)
        doc_name = doc_info["file_name"]
        
        # Add Document node
        G.add_node(doc_name, node_type="Document", color="#1E88E5", size=25, title=f"Document: {doc_name}")

        entities = extract_entities_from_text(doc_info["content"], doc_name, api_key=api_key)

        # 1. Equipment Nodes
        for eq in entities.get("equipment_tags", []):
            G.add_node(eq, node_type="Equipment", color="#FF6F00", size=30, title=f"Equipment Tag: {eq}")
            G.add_edge(doc_name, eq, relation="MENTIONS_EQUIPMENT")

        # 2. Personnel Nodes
        for person in entities.get("personnel", []):
            G.add_node(person, node_type="Personnel", color="#43A047", size=20, title=f"Staff: {person}")
            G.add_edge(doc_name, person, relation="AUTHOR_OR_INSPECTOR")

        # 3. Document Reference / Regulatory Nodes
        for dref in entities.get("document_references", []):
            G.add_node(dref, node_type="Regulation/Standard", color="#8E24AA", size=22, title=f"Standard: {dref}")
            G.add_edge(doc_name, dref, relation="REFERENCES_STANDARD")

        # 4. Sub-component Nodes
        for comp in entities.get("sub_components", []):
            G.add_node(comp, node_type="SubComponent", color="#00ACC1", size=18, title=f"Part: {comp}")
            G.add_edge(doc_name, comp, relation="CONTAINS_PART")

    # Add cross-equipment connections if they share SOPs or maintenance loops
    # e.g., Pump P-101 and Compressor C-202 both connected via LOTO & Shutdown loop
    G.add_edge("Pump P-101", "Compressor C-202", relation="INTERLOCKED_LOOP")
    G.add_edge("Pump P-101", "Valve V-303", relation="FEED_LINE")
    G.add_edge("Compressor C-202", "Heat Exchanger E-104", relation="INTERCOOLER_BYPASS")
    G.add_edge("Vessel V-401", "Heat Exchanger E-104", relation="CONFINED_SPACE_SOP")

    return G

def generate_static_graph_image(G: nx.Graph, output_path: str = "data/knowledge_graph.png"):
    """
    Render static Matplotlib visualization of the Knowledge Graph.
    """
    plt.figure(figsize=(12, 8), facecolor='#0E1117')
    pos = nx.spring_layout(G, k=0.4, iterations=50, seed=42)

    color_map = []
    size_map = []
    for node in G.nodes():
        ntype = G.nodes[node].get("node_type", "Document")
        if ntype == "Equipment":
            color_map.append('#FF8F00')
            size_map.append(1200)
        elif ntype == "Personnel":
            color_map.append('#2E7D32')
            size_map.append(700)
        elif ntype == "Regulation/Standard":
            color_map.append('#AB47BC')
            size_map.append(800)
        elif ntype == "SubComponent":
            color_map.append('#00BCD4')
            size_map.append(600)
        else:
            color_map.append('#1976D2') # Document
            size_map.append(900)

    nx.draw_networkx_nodes(G, pos, node_color=color_map, node_size=size_map, alpha=0.9)
    nx.draw_networkx_edges(G, pos, edge_color='#555555', width=1.2, alpha=0.6)
    nx.draw_networkx_labels(G, pos, font_size=8, font_color='#FFFFFF', font_weight='bold')

    plt.title("UNIFIED ASSET & OPERATIONS KNOWLEDGE GRAPH", color='#FFFFFF', fontsize=14, fontweight='bold', pad=15)
    plt.axis('off')
    plt.tight_layout()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=200, bbox_inches='tight', facecolor='#0E1117')
    plt.close()

def generate_pyvis_html(G: nx.Graph, output_path: str = "data/knowledge_graph.html"):
    """
    Generate interactive HTML network visualization using PyVis.
    """
    try:
        from pyvis.network import Network
        net = Network(height="550px", width="100%", bgcolor="#0E1117", font_color="white", notebook=False)
        net.from_nx(G)
        net.toggle_physics(True)
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        net.save_graph(output_path)
    except Exception as e:
        print(f"PyVis export warning: {e}")
