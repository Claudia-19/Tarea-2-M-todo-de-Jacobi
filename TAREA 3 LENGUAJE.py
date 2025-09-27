#Importacion de libreria 
import numpy as np

# Función para verificar si la matriz es diagonalmente dominante
def es_diagonalmente_dominante(A):
    n = len(A)
    for i in range(n):
        suma = sum(abs(A[i][j]) for j in range(n) if j != i)
        if abs(A[i][i]) <= suma:
            return False
    return True

# Método de Jacobi para resolver el sistema de ecuaciones Ax = b
def jacobi(A, b, tolerancia=0.0001, max_iter=1000):
    n = len(A)
    x = np.zeros(n)  # Inicialización de la solución
    x_new = np.zeros(n)

    for iteracion in range(max_iter):
        for i in range(n):
            suma = b[i]
            for j in range(n):
                if i != j:
                    suma -= A[i][j] * x[j]
            x_new[i] = suma / A[i][i]
        
        # Verificación de convergencia
        if np.linalg.norm(x_new - x, ord=np.inf) < tolerancia:
            return x_new
        
        # Actualizamos la solución
        x = x_new.copy()
    
    raise ValueError("El método no converge en el número máximo de iteraciones")

# Lectura de los datos de entrada
n = int(input())  # Número de variables
A = []
b = []

for i in range(n):
    fila = list(map(float, input().split()))
    A.append(fila[:-1])
    b.append(fila[-1])

A = np.array(A)
b = np.array(b)

# Verificar si la matriz es diagonalmente dominante
if es_diagonalmente_dominante(A):
    print("DD")
else:
    print("DND")

# Resolver el sistema usando el método de Jacobi
solucion = jacobi(A, b)

# Imprimir la solución con 4 decimales
print(" ".join(f"{x:.4f}" for x in solucion))
