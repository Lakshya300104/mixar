import os, sys, numpy as np

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from core_utils.mesh import load_mesh, save_json


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python check_geometry_properties.py <mesh_name>")
        exit()

    mesh_name = sys.argv[1]
    mesh_path = f"dataset/{mesh_name}.obj"
    output_dir = f"outputs/{mesh_name}"
    os.makedirs(output_dir, exist_ok=True)


    # Load mesh and compute basic geometry descriptors

    mesh, vertices = load_mesh(mesh_path)
    faces = mesh.faces

    centroid = vertices.mean(axis=0)
    v_min = vertices.min(axis=0)
    v_max = vertices.max(axis=0)
    bbox_size = v_max - v_min
    std_dev = vertices.std(axis=0)
    aspect_ratio = bbox_size.max() / bbox_size.min()

    print(f"\n[GEOMETRY CHECK] Mesh: {mesh_name}.obj")
    print("----------------------------------------")
    print(f"Centroid (mean): {centroid.round(4).tolist()}")
    print(f"Bounding box size (X,Y,Z): {bbox_size.round(4).tolist()}")
    print(f"Std deviation per axis: {std_dev.round(4).tolist()}")
    print(f"Aspect Ratio: {aspect_ratio:.3f}")


    # Interpret geometry results and create comments

    comments = []
    if np.all(np.abs(centroid) < 0.1):
        comments.append("Mesh is roughly centered near origin → Min–Max normalization is valid.")
    else:
        comments.append("Mesh is not centered (centroid offset detected) → Use Z-score or Unit Sphere normalization.")

    if aspect_ratio > 3:
        comments.append("Mesh is elongated → Z-score or Unit Sphere may perform better than Min–Max.")
    else:
        comments.append("Mesh is relatively uniform in shape → Min–Max normalization safe.")

    if len(vertices) > 5000:
        comments.append("High vertex count indicates smooth/organic model → consider Unit Sphere normalization.")


    # Choose two normalization methods adaptively

    if np.all(np.abs(centroid) < 0.1) and aspect_ratio < 3:
        methods = ["minmax", "unitsphere"]

    elif aspect_ratio > 3:
        methods = ["zscore", "unitsphere"]

    elif np.any(np.abs(centroid) > 0.1):
        methods = ["zscore", "minmax"]

    else:
        methods = ["minmax", "unitsphere"]


    if std_dev.max() > 10 * std_dev.min():
        metric = "MAE"  # large variance → outlier-prone geometry
    else:
        metric = "MSE"


    result = {
        "centroid": centroid.tolist(),
        "bbox_size": bbox_size.tolist(),
        "std_dev": std_dev.tolist(),
        "aspect_ratio": float(aspect_ratio),
        "suggestions": comments,
        "normalization_methods": methods,
        "error_metric": metric
    }

    
    save_json(result, os.path.join(output_dir, "geometry_analysis.json"))

    print("\n".join(comments))
    print(f"\nSelected normalization methods: {methods}")
    print(f"Selected error metric: {metric}")
    print(f"\nAnalysis saved to outputs/{mesh_name}/geometry_analysis.json\n")