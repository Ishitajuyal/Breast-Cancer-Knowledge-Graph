import streamlit as st
import streamlit.components.v1 as components
import pandas as pd

# Import the knowledge graph
from unified_graph import G

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Breast Cancer Knowledge Graph",
    layout="wide"
)

# -----------------------------
# Project Title and Description
# -----------------------------
st.title("🧬 Breast Cancer Knowledge Graph")

st.write("""
This project integrates data from three breast cancer studies
and represents the information as a knowledge graph.

The graph follows the structure:

Study → Patient → Sample → Cell Type

Using this graph, we can explore how different patients,
samples, and cell types are connected across studies.
""")

# -----------------------------
# Count Different Node Types
# -----------------------------
study_count = 0
patient_count = 0
sample_count = 0
cell_type_count = 0

for node, details in G.nodes(data=True):

    node_type = details.get("type")

    if node_type == "Study":
        study_count += 1

    elif node_type == "Patient":
        patient_count += 1

    elif node_type == "Sample":
        sample_count += 1

    elif node_type == "CellType":
        cell_type_count += 1

# -----------------------------
# Dataset Summary
# -----------------------------
st.subheader("📊 Dataset Summary")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Studies", study_count)
col2.metric("Patients", patient_count)
col3.metric("Samples", sample_count)
col4.metric("Cell Types", cell_type_count)

# -----------------------------
# Samples in Each Study
# -----------------------------
st.subheader("📁 Samples Per Study")

study_samples = {
    "Azizi2018": 59,
    "Bassez2021": 42,
    "Pal2021": 41
}

study_df = pd.DataFrame(
    list(study_samples.items()),
    columns=["Study", "Samples"]
)

st.bar_chart(study_df.set_index("Study"))

# -----------------------------
# Cell Type Distribution
# -----------------------------
st.subheader("🔬 Cell Type Distribution")

cell_type_counts = {}

for node, details in G.nodes(data=True):

    if details.get("type") == "CellType":

        # Count how many nodes are connected
        connected_nodes = len(list(G.neighbors(node)))

        cell_type_counts[node] = connected_nodes

cell_df = pd.DataFrame(
    list(cell_type_counts.items()),
    columns=["Cell Type", "Count"]
)

cell_df = cell_df.sort_values(
    by="Count",
    ascending=False
)

st.bar_chart(
    cell_df.head(10).set_index("Cell Type")
)

# -----------------------------
# Network Statistics
# -----------------------------
st.subheader("🌐 Network Statistics")

col1, col2 = st.columns(2)

col1.metric(
    "Total Nodes",
    G.number_of_nodes()
)

col2.metric(
    "Total Edges",
    G.number_of_edges()
)

# -----------------------------
# Top Cell Types Table
# -----------------------------
st.subheader("🧫 Most Common Cell Types")

st.dataframe(
    cell_df.head(10),
    use_container_width=True
)


st.subheader("🎨 Graph Legend")

st.markdown("""
🔴 **Red** → Study

🔵 **Blue** → Patient

🟢 **Green** → Sample

🟠 **Orange** → Cell Type
""")

# -----------------------------
# Interactive Graph
# -----------------------------
st.subheader("🕸 Interactive Knowledge Graph")

with open("knowledge_graph.html", "r", encoding="utf-8") as file:
    graph_html = file.read()

components.html(
    graph_html,
    height=1200,
    width=1600,
    scrolling=True
)


st.subheader("📌 Graph Insights")

st.write(f"""
• Total Studies: {study_count}

• Total Patients: {patient_count}

• Total Samples: {sample_count}

• Total Cell Types: {cell_type_count}

• Total Connections: {G.number_of_edges()}
""")


st.subheader("📖 Conclusion")

st.write("""
This knowledge graph integrates three breast cancer studies
and represents relationships between studies, patients,
samples, and cell types.

The graph helps identify important biological connections
and provides a unified view of multi-study cancer datasets.
""")