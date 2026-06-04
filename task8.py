import numpy as np

n, m = 3, 4
A = np.random.rand(n, m)
B = np.random.rand(m)
C = np.random.rand(m, n)
D = np.random.rand(m)

result = 5 * A @ B + C.T @ D
print(result.shape)  # (n,)