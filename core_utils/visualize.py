
# This particular code is to code utilities for visualizing errors and reconstructed meshes.
# The purpose is still the same, reusability and better readability

import matplotlib.pyplot as plt
import numpy as np
import os

def plot_error_bar(metric_axis, title, output_path):
    axes = ['X', 'Y', 'Z']
    plt.figure()
    plt.bar(axes, metric_axis, color=['#FF6F61', '#6B8E23', '#4682B4'])
    plt.title(title)
    plt.ylabel("Error Value")
    plt.xlabel("Axis")
    plt.tight_layout()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path)
    plt.close()


def compare_mesh_scatter(original, reconstructed, output_path, title="Mesh Comparison"):
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')
    idx = np.random.choice(len(original), min(3000, len(original)), replace=False)
    ax.scatter(original[idx, 0], original[idx, 1], original[idx, 2], s=1, c='blue', label='Original')
    ax.scatter(reconstructed[idx, 0], reconstructed[idx, 1], reconstructed[idx, 2], s=1, c='red', label='Reconstructed')
    ax.set_title(title)
    plt.legend()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path)
    plt.close()
