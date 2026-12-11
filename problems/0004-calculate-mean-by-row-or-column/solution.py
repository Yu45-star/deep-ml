import numpy as np

def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    matrix = np.array(matrix)

    if mode == "row":
        means = np.mean(matrix, axis=1).tolist()

    elif mode == "column":
        means = np.mean(matrix, axis=0).tolist()
    
    return means