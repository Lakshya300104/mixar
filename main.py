#This is the main file. We need to run only this file to execute all inputs at once
#The file will automatically take input of the .obj files kept in the dataset folder
#All the inputs will be processed one by one and output will be stored in outputs folder

import os
import subprocess
from pathlib import Path

if __name__ == "__main__":
    print("\n=== Starting Mesh Processing Pipeline ===\n")

    dataset_dir = Path("dataset")
    mesh_files = [f for f in dataset_dir.glob("*.obj")]

    if not mesh_files:
        print("No .obj files found in dataset/")
        exit()

    for mesh_file in mesh_files:
        mesh_name = mesh_file.stem
        print(f"\n PROCESSING {mesh_name.upper()}\n")
        os.makedirs(f"outputs/{mesh_name}", exist_ok=True)

        for task in [
            "check_geometry_properties.py",
            "task1.py",
            "task2.py",
            "task3.py",
        ]:
            print(f"\n>>> Running {task} for {mesh_name}")
            result = subprocess.run(["python", f"tasks/{task}", mesh_name])
            if result.returncode != 0:
                print(f"Error running {task} for {mesh_name}")
                break

    print("\nAll Mesh Files Processed ")
