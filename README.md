# Breast Cancer Knowledge Graph

## Overview

This project integrates multiple breast cancer studies into a unified knowledge graph.

The graph captures relationships between:

- Study
- Patient
- Sample
- Cell Type

## Datasets Used

1. Azizi 2018
2. Bassez 2021
3. Pal 2021

## Technologies

- Python
- Pandas
- NetworkX
- PyVis
- Streamlit

## Graph Structure

Study
│
├── Patient
│
├── Sample
│
└── Cell Type

## Files

- unified_graph.py → Builds the graph
- evaluate_graph.py → Evaluates graph statistics
- app.py → Streamlit visualization

## Run

Generate graph:

python unified_graph.py

Evaluate graph:

python evaluate_graph.py

Launch app:

streamlit run app.py

Dataset files are not included due to size limitations.
