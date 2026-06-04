import numpy as np

# 4×1×3 и 12×1
a = np.random.rand(4, 1, 3)
b = np.random.rand(12, 1)

# Broadcasting: (4,1,3) * (12,1) → (4,12,3)
result = a * b
print(f"Размер результата: {result.shape}")  # (4, 12, 3)