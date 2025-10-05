#!/usr/bin/env python3
# add import and helper functions here
import numpy as np


def hello():
    print("hello world")

def L2_squared(X):
    #||a - b||^2 = ||a||^2 + ||b||^2 - 2 * a·b
    norms_squared = np.sum(X**2, axis =1)
    cross = 2 * np.dot(x, X.T)
    distance_matrix = norms_squared[:, None] - cross + norms_squared[None, :]
    return np.maximum(distance_matrix, 0)

def matrices():
    np.random.seed(42)
    A = np.random.normal(size=(4, 4))
    B = np.random.normal(size=(4, 2))
    print(str(A@B))

if __name__ == "__main__":
    # code goes here
    hello()
    matrices()
    np.random.seed(42)
    x = np.random.normal(size=(4, 10))
    print(L2_squared(x))