
MIXAR – 3D Mesh Processing and Reconstruction Pipeline

OVERVIEW

This project implements a fully automated 3D Mesh Analysis and Reconstruction pipeline.
It dynamically selects the two most appropriate normalization and quantization methods
for each `.obj` model, reconstructs them, and computes quantitative reconstruction errors
(MSE or MAE).

The pipeline is modular, scalable, and dataset-driven — requiring no manual configuration.

---

FEATURES

• Dynamic geometry analysis to select two best normalization methods per mesh.
• Normalization, quantization, and dequantization of 3D vertex coordinates.
• Automatic error evaluation (MSE / MAE) and per-axis visualization.
• Adaptive summary generation per model.
• Unified dataset structure that processes all `.obj` files automatically.

---

FOLDER STRUCTURE

Mixar
│
├── core_utils
│   ├── mesh.py
│   └── visualize.py
│
├── dataset
│   ├── person.obj
│   ├── branch.obj
│   ├── fence.obj
│   ├── table.obj
│   ├── girl.obj
│   ├── talwar.obj
│   ├── cylinder.obj
│   └── explosive.obj
│
├── outputs
│   ├── person
│   ├── branch
│   └── ...
│
├── tasks
│   ├── check_geometry_properties.py
│   ├── task1.py
│   ├── task2.py
│   ├── task3.py
│   └── generate_summary.py
│
└── main.py

---

INSTALLATION

1. Make sure Python 3.10 or newer is installed.
2. Install required libraries using pip:

   pip install -r requirements.txt

---

HOW TO RUN

1. Run the complete pipeline for all meshes:

   python main.py

2. Generate summaries for each mesh after processing:

   python tasks/generate_summary.py

All outputs (JSONs, OBJ reconstructions, plots, and summary text files)
will be saved inside the "outputs/<mesh_name>/" directory.

---

OUTPUTS PER MESH

geometry_analysis.json    → Chosen normalization methods and error metric
basic_info.json           → Vertex, face, and bounding box data
normalized/               → Normalized meshes and parameter files
quantized/                → Quantized and dequantized files
reconstructed_*.obj       → Reconstructed meshes
compare_*.png, *_error.png → Visual comparisons and error plots
summary.txt               → 5–10 line report summarizing results

---

OBSERVATIONS

• Min–Max normalization performs best for centered, balanced meshes (e.g., table, person).
• Z-Score normalization works well for off-centered or elongated meshes (e.g., branch, fence).
• Unit Sphere normalization preserves organic shapes with high vertex density (e.g., girl, talwar).
• MSE is stable for uniform distributions; MAE is more robust to outliers.
• Dynamic dual-normalization consistently achieved lower reconstruction errors across meshes.



