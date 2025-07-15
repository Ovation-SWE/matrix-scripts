import numpy as np

def is_singular(matrix):
    """
    Checks if a square matrix is singular or non-singular.
    Returns True if singular, False otherwise.
    """
    if matrix.shape[0] != matrix.shape[1]:
        raise ValueError("Matrix must be square.")

    determinant = np.linalg.det(matrix)
    print(f"Determinant: {determinant:.4f}")

    return np.isclose(determinant, 0)

# Example usage:
M = np.array([
    [-1, 2],
    [4, -8]
])

if is_singular(M):
    print("Matrix is singular (non-invertible).")
else:
    print("Matrix is non-singular (invertible).")
