import numpy as np

a = np.random.rand(4, 1, 3)
b = np.random.rand(12, 1)

result = a * b
print(f"Размер результата: {result.shape}")  # (4, 12, 3)