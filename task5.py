import numpy as np
import time

def mult(A, B):
    # матричное умножение без np
    n = A.shape[0]
    result = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            result[i, j] = np.sum(A[i, :] * B[:, j])
    return result

def el_mult(A, B):
    # поэлементное без np
    return np.array([[A[i, j] * B[i, j] for j in range(A.shape[1])] for i in range(A.shape[0])])

def np_mult(A, B):
    return np.dot(A, B)

def np_el_mult(A, B):
    return A * B

# Тест
n = 1000  # 100000 слишком большой
A = np.random.rand(n, n)
B = np.random.rand(n, n)

start = time.time()
_ = mult(A, B)
t1 = time.time() - start

start = time.time()
_ = el_mult(A, B)
t2 = time.time() - start

start = time.time()
_ = np_mult(A, B)
t3 = time.time() - start

start = time.time()
_ = np_el_mult(A, B)
t4 = time.time() - start

print(f"mult (без np): {t1:.4f} сек")
print(f"el_mult (без np): {t2:.4f} сек")
print(f"np_mult: {t3:.4f} сек")
print(f"np_el_mult: {t4:.4f} сек")
print(f"np_mult быстрее mult в {t1/t3:.1f} раз")