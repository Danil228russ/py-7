import numpy as np

def make_field(size):
  
    return np.fromfunction(lambda i, j: ((i + j) % 2).astype(np.int8), (size, size))


print(make_field(8))  