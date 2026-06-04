import numpy as np

x = np.linspace(-2*np.pi, 2*np.pi, 1000)
result = np.sin(x)**2 + np.cos(x)**2
print(np.allclose(result, 1))  # True