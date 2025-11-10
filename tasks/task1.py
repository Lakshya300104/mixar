# This file will include the core utilities we created and perform the TASK 1 and save the outputs
'''
1. Load .obj meshes using libraries such as trimesh or open3d. 
2. Extract vertex coordinates (x, y, z) as a NumPy array. 
3. Print basic statistics: 
        Number of vertices 
        Minimum, maximum, mean, and standard deviation per axis 
4. Visualize the original mesh (optional).

'''


import os, sys, numpy as np, matplotlib.pyplot as plt

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from core_utils.mesh import load_mesh, save_json

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python task1.py <mesh_name>")
        exit()

    mesh_name = sys.argv[1]
    mesh_path = f"dataset/{mesh_name}.obj"
    output_dir = f"outputs/{mesh_name}"
    os.makedirs(output_dir, exist_ok=True)

    mesh, vertices = load_mesh(mesh_path)
    faces = mesh.faces

    centroid = vertices.mean(axis=0)
    v_min = vertices.min(axis=0)
    v_max = vertices.max(axis=0)
    bbox_size = v_max - v_min
    num_vertices = len(vertices)
    num_faces = len(faces)

    info = {
        "num_vertices": num_vertices,
        "num_faces": num_faces,
        "centroid": centroid.tolist(),
        "bbox_size": bbox_size.tolist()
    }
    save_json(info, os.path.join(output_dir, "basic_info.json"))

    fig = plt.figure(figsize=(6, 5))
    ax = fig.add_subplot(111, projection="3d")
    ax.scatter(vertices[:, 0], vertices[:, 1], vertices[:, 2], s=0.5, c="blue")
    ax.set_title(f"3D Vertex Distribution - {mesh_name}")
    plt.savefig(os.path.join(output_dir, "vertex_distribution.png"))
    plt.close()

    fig, axes = plt.subplots(1, 3, figsize=(12, 4))
    axes[0].hist(vertices[:, 0], bins=40, color="red")
    axes[1].hist(vertices[:, 1], bins=40, color="green")
    axes[2].hist(vertices[:, 2], bins=40, color="blue")
    for i, lbl in enumerate(["X", "Y", "Z"]):
        axes[i].set_title(f"{lbl}-Axis Distribution")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "axis_distribution.png"))
    plt.close()
