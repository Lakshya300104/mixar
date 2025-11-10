#Task 2 is done in this code by reusing the code from core_utils and fine tuning ti for our purpose
'''

1. Implement two normalization methods of your choice (for example, Min–Max and 
Unit Sphere). 
2. For each method: 
        Normalize all vertex coordinates. 
        Quantize with a bin size of 1024. 
3. Save the quantized mesh as .ply or .obj. 
4. Visualize both the normalized and quantized meshes. 

'''

import os, sys, numpy as np, matplotlib.pyplot as plt

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from core_utils.mesh import (
    load_mesh, save_mesh, quantize, dequantize,
    normalize_minmax, normalize_zscore, normalize_unitsphere,
    save_json, load_json
)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python task2.py <mesh_name>")
        exit()

    mesh_name = sys.argv[1]
    mesh_path = f"dataset/{mesh_name}.obj"
    output_dir = f"outputs/{mesh_name}"
    os.makedirs(os.path.join(output_dir, "normalized"), exist_ok=True)
    os.makedirs(os.path.join(output_dir, "quantized"), exist_ok=True)

    mesh, vertices = load_mesh(mesh_path)
    faces = mesh.faces


    # Dynamically load the chosen normalization methods

    analysis_path = os.path.join(output_dir, "geometry_analysis.json")
    if os.path.exists(analysis_path):
        decision = load_json(analysis_path)
        methods = decision.get("normalization_methods", ["minmax", "unitsphere"])
    else:
        methods = ["minmax", "unitsphere"]

    method_funcs = {
        "minmax": normalize_minmax,
        "zscore": normalize_zscore,
        "unitsphere": normalize_unitsphere
    }


    # Apply each selected normalization and quantization

    for method in methods:
        norm_func = method_funcs[method]
        normed, params = norm_func(vertices)

        # Save normalized mesh
        save_mesh(normed, faces, os.path.join(output_dir, "normalized", f"{method}_normalized.obj"))
        save_json(params, os.path.join(output_dir, "normalized", f"{method}_params.json"))

        # Quantization
        if method == "unitsphere":
            q = quantize((normed + 1) / 2)
        else:
            q = quantize(normed)
        np.save(os.path.join(output_dir, "quantized", f"{method}_quantized.npy"), q)

        # Optional quick dequantization for visual check
        dq_visual = dequantize(q)
        save_mesh(dq_visual, faces, os.path.join(output_dir, "quantized", f"{method}_quantized.ply"))

        # Visualization
        fig = plt.figure(figsize=(6, 5))
        ax = fig.add_subplot(111, projection="3d")
        sample = np.random.choice(len(vertices), min(3000, len(vertices)), replace=False)
        ax.scatter(vertices[sample, 0], vertices[sample, 1], vertices[sample, 2], s=0.5, c="red", label="Original")
        ax.scatter(normed[sample, 0], normed[sample, 1], normed[sample, 2], s=0.5, c="green", label=f"{method} normalized")
        ax.legend()
        ax.set_title(f"Before vs After Normalization ({method}) - {mesh_name}")
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, f"norm_compare_{method}.png"))
        plt.close()

