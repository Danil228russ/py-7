import numpy as np

# a) массив 3x4 из 3
arg_1 = np.full((3, 4), 3)

# b) массив 2x4 случайные целые 0-9
arg_2 = np.random.randint(0, 10, size=(2, 4))

# c) количество элементов
print(f"Элементов в arg_1: {arg_1.size}")
print(f"Элементов в arg_2: {arg_2.size}")

# d) соединение по оси 0
arg_12 = np.concatenate((arg_1, arg_2), axis=0)

# e) массив из кортежа
arg_3 = np.array((1, 8, 6, 5, 8, 3))

# f) умножить на 3 и прибавить 1
arg_4 = arg_3 * 3 + 1

# g) преобразовать в 2x3
arg_5 = arg_3.reshape(2, 3)

# h) минимумы вдоль первой оси (по строкам)
min_along_axis0 = np.min(arg_5, axis=0)

# i) среднее арифметическое всех элементов
mean_all = np.mean(arg_5)

# j) квадраты чисел от 0 до 10
arg_6 = np.arange(11) ** 2

# k) каждый второй элемент
print(arg_6[::2])

# l) в обратном порядке
print(arg_6[::-1])

# m) каждому второму элементу присвоить 2
arg_6[::2] = 2

# n) проверка наличия 49
print(49 in arg_6)

# o) отрицательные элементы из A в B
A = np.random.randint(-10, 10, size=(4, 5))
B = A[A < 0]