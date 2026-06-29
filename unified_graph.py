# =====================================================
# Breast Cancer Knowledge Graph
# Study → Patient → Sample → Cell Type
# =====================================================

import pandas as pd
import networkx as nx
from pyvis.network import Network
import pickle

# Create empty graph
G = nx.Graph()


# =====================================================
# Function to add study data
# =====================================================
def add_study(study_name, samples_df, cells_df):

    print(f"Adding {study_name}...")

    # Add Study node
    G.add_node(study_name, type="Study")

    # Sample column required
    if "sample" not in samples_df.columns:
        print(f"Sample column missing in {study_name}")
        return

    has_patient = "patient" in samples_df.columns

    # ----------------------------------------------
    # Study → Patient → Sample
    # ----------------------------------------------
    for _, row in samples_df.iterrows():

        sample = str(row["sample"]).strip()

        if has_patient:
            patient = str(row["patient"]).strip()
        else:
            patient = sample

        if patient.lower() in ["", "nan", "none"]:
            patient = sample

        G.add_node(patient, type="Patient")
        G.add_node(sample, type="Sample")

        G.add_edge(study_name, patient)
        G.add_edge(patient, sample)

    # ----------------------------------------------
    # Sample → Cell Type
    # ----------------------------------------------
    if "cell_type" not in cells_df.columns:
        print(f"cell_type column missing in {study_name}")
        return

    added_pairs = set()

    for _, row in cells_df.iterrows():

        sample = str(row.get("sample", "")).strip()
        cell_type = str(row.get("cell_type", "")).strip()

        if sample.lower() in ["", "nan", "none"]:
            continue

        if cell_type.lower() in ["", "nan", "none"]:
            continue

        pair = (sample, cell_type)

        if pair in added_pairs:
            continue

        added_pairs.add(pair)

        # --------------------------
        # Fix missing sample nodes
        # --------------------------
        # Sirf wahi samples add karo jo Samples.csv me hain

        if sample not in G:
            continue

        G.add_node(cell_type, type="CellType")

        G.add_edge(sample, cell_type)


# =====================================================
# AZIZI 2018
# =====================================================

print("Loading Azizi2018...")

azizi_samples = pd.read_csv(
    "data/Meta-data_Azizi2018_Breast/Samples.csv"
)

azizi_10x = pd.read_csv(
    "data/Meta-data_Azizi2018_Breast/10x/Cells.csv"
)

azizi_indrop = pd.read_csv(
    "data/Meta-data_Azizi2018_Breast/inDrop/Cells.csv"
)

azizi_cells = pd.concat(
    [azizi_10x, azizi_indrop],
    ignore_index=True
)

add_study(
    "Azizi2018",
    azizi_samples,
    azizi_cells
)


# =====================================================
# BASSEZ 2021
# =====================================================

print("Loading Bassez2021...")

bassez_samples = pd.read_csv(
    "data/Meta-data_Bassez2021_Breast/Samples.csv"
)

bassez_cells = pd.read_csv(
    "data/Meta-data_Bassez2021_Breast/Cells.csv"
)

add_study(
    "Bassez2021",
    bassez_samples,
    bassez_cells
)


# =====================================================
# PAL 2021
# =====================================================

print("Loading Pal2021...")

pal_samples = pd.read_csv(
    "data/Meta-data_Pal2021_Breast/Samples.csv"
)

cell_files = [
    "data/Meta-data_Pal2021_Breast/Group1/Cells1.csv",
    "data/Meta-data_Pal2021_Breast/Group2/Cells2.csv",
    "data/Meta-data_Pal2021_Breast/Group3/Cells3.csv",
    "data/Meta-data_Pal2021_Breast/Group4/Cells4.csv",
    "data/Meta-data_Pal2021_Breast/Group5/Cells5.csv"
]

all_cells = []

for file in cell_files:

    try:
        df = pd.read_csv(file)
        all_cells.append(df)

    except Exception:
        print(f"Could not load: {file}")

if len(all_cells) > 0:
    pal_cells = pd.concat(all_cells, ignore_index=True)
else:
    pal_cells = pd.DataFrame()

add_study(
    "Pal2021",
    pal_samples,
    pal_cells
)


# =====================================================
# Colors
# =====================================================

colors = {
    "Study": "red",
    "Patient": "blue",
    "Sample": "green",
    "CellType": "orange"
}

for node, data in G.nodes(data=True):

    node_type = data.get("type")

    if node_type in colors:
        data["color"] = colors[node_type]


# =====================================================
# Create Visualization
# =====================================================

net = Network(
    height="1200px",
    width="100%",
    bgcolor="white"
)

net.from_nx(G)

net.barnes_hut(
    gravity=-8000,
    central_gravity=0.1,
    spring_length=400,
    spring_strength=0.01
)

net.save_graph("knowledge_graph.html")


# =====================================================
# Save Graph
# =====================================================

with open("knowledge_graph.gpickle", "wb") as f:
    pickle.dump(G, f)


# =====================================================
# Final Summary
# =====================================================

print("\nKnowledge Graph Created Successfully")
print("Total Nodes :", G.number_of_nodes())
print("Total Edges :", G.number_of_edges())