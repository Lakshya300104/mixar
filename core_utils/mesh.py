#This particular file is responsible for performing all the task listed in the assignment.
#Purpose of this file is to ensure code reusability and ensure better code readability.

import numpy as np
import trimesh
import os
import json 

#These are all the libraries that will be used in the code

#Code for taking the input processing it and produce the output as mentioned in Task 1

def load_mesh(mesh_path):
    mesh = trimesh.load(mesh_path)
    vertices = np.array(mesh.vertices)
    return mesh, vertices

def save_mesh(vertices, faces, output_path):
    os.makedirs(os.path.dirname(output_path), exist_ok= True)
    mesh = trimesh.Trimesh(vertices=vertices, faces=faces)
    mesh.export(output_path)

def save_json(data, path):
    os.makedirs(os.path.dirname(path), exist_ok= True)
    with open(path, "w") as f:
        json.dump(data, f, indent =4)

def load_json(path):
    with open(path, "r") as f:
        return json.load(f)
    

#Below are the codes for all 3 normalization required. 
#The normalization to used will be decided during the processing of the specific input

def normalize_minmax(vertices):
    v_min = vertices.min(axis=0)
    v_max = vertices.max(axis = 0)
    normalized = (vertices - v_min)/(v_max-v_min)
    params = {"v_min": v_min.tolist(), "v_max": v_max.tolist()}
    return normalized, params

def normalize_zscore(vertices):
    mean = vertices.mean(axis=0)
    std = vertices.std(axis=0)
    normalized = (vertices-mean)/std
    params = {"mean":mean.tolist(), "std": std.tolist()}
    return normalized, params

def normalize_unitsphere(vertices):
    center = vertices.mean(axis=0)
    centered = vertices-center
    scale = np.max(np.linalg.norm(centered, axis=1))
    normalized = centered/scale
    params = {"center": center.tolist(), "scale": scale.tolist()}
    return normalized, params

#Codes for Quantization and Dequantization
def quantize(vertices, bins=1024):
    return np.floor(vertices*(bins-1)).astype(int)

def dequantize(quantized, bins=1024):
    return quantized/(bins-1)

#Codes for Denormalization
def denormalize_minmax(vertices, v_min, v_max):
    return vertices * (v_max - v_min) + v_min


def denormalize_zscore(vertices, mean, std):
    return vertices * std + mean


def denormalize_unitsphere(vertices, center, scale):
    return vertices * scale + center

#Codes for Error Matrices

def compute_mse(original, reconstructed):
    mse_axis = np.mean((original - reconstructed) ** 2, axis=0)
    mse_total = float(np.mean(mse_axis))
    return mse_axis, mse_total


def compute_mae(original, reconstructed):
    mae_axis = np.mean(np.abs(original - reconstructed), axis=0)
    mae_total = float(np.mean(mae_axis))
    return mae_axis, mae_total