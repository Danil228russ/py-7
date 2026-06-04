import numpy as np

def super_sort(rows, cols):
    A = np.random.randint(1, 101, size=(rows, cols))
    B = A.copy()
    
    # четные столбцы (индексы 0,2,4...) — по возрастанию
    B[:, ::2] = np.sort(B[:, ::2], axis=0)
    # нечетные столбцы — по убыванию
    B[:, 1::2] = np.sort(B[:, 1::2], axis=0)[::-1]
    
    return (A, B)

# Вызов функции с выводом результата
rows, cols = 5, 6  # например, 5 строк и 6 столбцов
A, B = super_sort(rows, cols)

print("Матрица A (исходная):")
print(A)
print("\nМатрица B (чётные столбцы по возрастанию, нечётные по убыванию):")
print(B)