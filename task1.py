import numpy as np
arg_1 = np.full((3, 4), 3)
arg_2 = np.random.randint(0, 10, size=(2, 4))
print(f"Элементов в arg_1: {arg_1.size}")
print(f"Элементов в arg_2: {arg_2.size}")
arg_12 = np.concatenate((arg_1, arg_2), axis=0)
arg_3 = np.array((1, 8, 6, 5, 8, 3))
arg_4 = arg_3 * 3 + 1
arg_5 = arg_3.reshape(2, 3)
min_along_axis0 = np.min(arg_5, axis=0)
mean_all = np.mean(arg_5)
arg_6 = np.arange(11) ** 2
print(arg_6[::2])
print(arg_6[::-1])
arg_6[::2] = 2
print(49 in arg_6)
A = np.random.randint(-10, 10, size=(4, 5))
B = A[A < 0]