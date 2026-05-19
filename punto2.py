import random
import numpy as np

print(" Determinante de una matriz ")
n = int(input("Ingresa el tamaño de la matriz (N): "))

matriz = [[random.randint(1, 20) for _ in range(n)] for _ in range(n)]

print("\nMatriz generada:")
for fila in matriz:
    print(fila)
    
det = round(np.linalg.det(matriz), 2)
print("\nEl determinante de la matriz es:", det)
