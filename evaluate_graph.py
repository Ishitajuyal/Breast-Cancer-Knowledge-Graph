import pickle

with open("knowledge_graph.gpickle", "rb") as f:
    G = pickle.load(f)

print("\n=== Graph Summary ===")

print("Nodes :", G.number_of_nodes())
print("Edges :", G.number_of_edges())

studies = 0
patients = 0
samples = 0
celltypes = 0

for node, data in G.nodes(data=True):

    if data.get("type") == "Study":
        studies += 1

    elif data.get("type") == "Patient":
        patients += 1

    elif data.get("type") == "Sample":
        samples += 1

    elif data.get("type") == "CellType":
        celltypes += 1

print()
print("Studies   :", studies)
print("Patients  :", patients)
print("Samples   :", samples)
print("CellTypes :", celltypes)


print("\nNodes Without Type:")

for node, data in G.nodes(data=True):

    if "type" not in data:
        print(node)