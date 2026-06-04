import numpy as np

def make_field(size):
    # создаем матрицу с чередованием 0 и 1
    # сумма индексов % 2: (i+j) % 2, для левой верхней белой (1)
    return np.fromfunction(lambda i, j: ((i + j) % 2).astype(np.int8), (size, size))

# проверка:
print(make_field(8))  # обычная шахматная доска