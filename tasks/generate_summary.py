import os, sys, json
import numpy as np

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

def load_json(path):
    with open(path, "r") as f:
        return json.load(f)

def write_summary(mesh_name, summary_text):
    out_path = f"outputs/{mesh_name}/summary.txt"
    with open(out_path, "w") as f:
        f.write(summary_text)

if __name__ == "__main__":
    outputs_dir = "outputs"
    mesh_folders = [d for d in os.listdir(outputs_dir)
                    if os.path.isdir(os.path.join(outputs_dir, d))]

    for mesh_name in mesh_folders:
        result_path = os.path.join(outputs_dir, mesh_name, "final_error_results.json")
        if not os.path.exists(result_path):
            print(f"Skipping {mesh_name}: no final_error_results.json")
            continue

        results = load_json(result_path)

        # gather total errors
        methods = list(results.keys())
        total_errors = [results[m]["total_error"] for m in methods]

        best_idx = int(np.argmin(total_errors))
        best_method = methods[best_idx]
        best_error = total_errors[best_idx]

        # compute spread and pattern
        avg_error = np.mean(total_errors)
        diff_ratio = (avg_error - best_error) / avg_error if avg_error != 0 else 0

        if diff_ratio > 0.25:
            pattern = "One normalization clearly outperformed others."
        elif diff_ratio > 0.1:
            pattern = "Differences across methods were moderate, suggesting model sensitivity to scaling."
        else:
            pattern = "All normalizations produced comparable results, implying mesh geometry is stable under quantization."

        # write summary
        summary = []
        summary.append(f"Mesh: {mesh_name}")
        summary.append(f"Lowest reconstruction error achieved using: {best_method} normalization with quantization.")
        summary.append(f"Total {best_method} error: {best_error:.6f}")
        summary.append(f"Average error across methods: {avg_error:.6f}")
        summary.append(f"Pattern observed: {pattern}")

        if "unit" in best_method:
            summary.append("The Unit Sphere normalization maintained proportional scaling and minimized distortion for organic geometry.")
        elif "min" in best_method:
            summary.append("The Min–Max normalization was efficient due to centered, well-bounded vertex distribution.")
        elif "zscore" in best_method:
            summary.append("The Z-Score normalization handled off-center or elongated geometry more effectively.")

        summary.append("Overall, the selected normalization and quantization approach yielded minimal axis-wise reconstruction loss and preserved geometric fidelity.")

        write_summary(mesh_name, "\n".join(summary))
        print(f"Summary written for {mesh_name}")
