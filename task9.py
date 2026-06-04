import numpy as np

X = np.array([[-3, 4, 1], [4, 3, 1]])
y = np.array([10, 12])
lam = 0.1
I_n = np.eye(3)  # единичная 3x3

theta = np.linalg.inv(X.T @ X + lam * I_n) @ X.T @ y
print(theta)