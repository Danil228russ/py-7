import numpy as np

def super_sort(rows, cols):
    A = np.random.randint(1, 101, size=(rows, cols))
    B = A.copy()
    
    
    B[:, ::2] = np.sort(B[:, ::2], axis=0)
    # нечетные столбцы — по убыванию
    B[:, 1::2] = np.sort(B[:, 1::2], axis=0)[::-1]
    
    return (A, B)


A, B = super_sort(rows, cols)

print("Матрица A (исходная):")
print(A)
print("\nМатрица B (чётные столбцы по возрастанию, нечётные по убыванию):")
print(B)