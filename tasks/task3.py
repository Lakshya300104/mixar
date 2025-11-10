#The snippet reuse the codes from core utils to complete task 3

'''
TASK 3
1.For each normalization and quantization combination: 
         Dequantize to recover normalized coordinates. 
         Denormalize to recover the original scale. 
2. Compute Mean Squared Error (MSE) or Mean Absolute Error (MAE) between: 
         Original mesh vertices 
         Reconstructed vertices 
3. Visualize reconstructed meshes. 
4. Plot reconstruction error per axis (x, y, z) using Matplotlib. 
'''


import os, sys, numpy as np

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from core_utils.mesh import (
    load_mesh, save_mesh, dequantize,
    denormalize_minmax, denormalize_zscore, denormalize_unitsphere,
    compute_mse, compute_mae, load_json, save_json
)
from core_utils.visualize import plot_error_bar, compare_mesh_scatter

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python task3.py <mesh_name>")
        exit()

    mesh_name = sys.argv[1]
    base_dir = f"outputs/{mesh_name}"
    mesh_path = f"dataset/{mesh_name}.obj"

    decision = load_json(os.path.join(base_dir, "geometry_analysis.json"))
    methods = decision["normalization_methods"]
    metric = decision["error_metric"]

    mesh, vertices = load_mesh(mesh_path)
    faces = mesh.faces

    print(f"\n[Task 3] Reconstructing {mesh_name} using {methods} | Metric: {metric}\n")

    denorm_funcs = {
        "minmax": denormalize_minmax,
        "zscore": denormalize_zscore,
        "unitsphere": denormalize_unitsphere
    }

    results = {}

    for method in methods:
        q_path = os.path.join(base_dir, "quantized", f"{method}_quantized.npy")
        q = np.load(q_path)
        dq = dequantize(q)

        params = load_json(os.path.join(base_dir, "normalized", f"{method}_params.json"))

        if method == "minmax":
            recon = denorm_funcs[method](dq, np.array(params["v_min"]), np.array(params["v_max"]))
        elif method == "zscore":
            recon = denorm_funcs[method](dq, np.array(params["mean"]), np.array(params["std"]))
        elif method == "unitsphere":
            dq = dq * 2 - 1
            recon = denorm_funcs[method](dq, np.array(params["center"]), params["scale"])

        if metric == "MSE":
            axis_err, total_err = compute_mse(vertices, recon)
        else:
            axis_err, total_err = compute_mae(vertices, recon)

        results[method] = {"axis_error": axis_err.tolist(), "total_error": total_err}

        save_mesh(recon, faces, os.path.join(base_dir, f"reconstructed_{method}.obj"))
        plot_error_bar(axis_err, f"{metric} per axis ({method})", os.path.join(base_dir, f"{metric.lower()}_{method}.png"))
        compare_mesh_scatter(vertices, recon, os.path.join(base_dir, f"compare_{method}.png"), f"{method} reconstruction")

        print(f"{method} reconstruction done | {metric} = {total_err:.6f}")

    save_json(results, os.path.join(base_dir, "final_error_results.json"))
    print(f"\n[Task 3] Completed error analysis for {mesh_name}.\n")
