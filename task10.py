import numpy as np

def solve_system():
    print("Введите коэффициенты системы:")
    a11 = float(input("a11: "))
    a12 = float(input("a12: "))
    a21 = float(input("a21: "))
    a22 = float(input("a22: "))
    b1 = float(input("b1: "))
    b2 = float(input("b2: "))
    
    A = np.array([[a11, a12], [a21, a22]])
    B = np.array([b1, b2])
    
    det = np.linalg.det(A)
    
    if abs(det) < 1e-10:
        print("Система не имеет решения или имеет бесконечно много решений (определитель = 0)")
    else:
        x = np.linalg.solve(A, B)
        print(f"x = {x[0]}, y = {x[1]}")

solve_system()