import numpy as np

# Matriz de coeficientes A
A = np.array([[0.55, 0.25, 0.25],
              [0.30, 0.45, 0.20],
              [0.15, 0.30, 0.55]])

# Vector de resultados b
b = np.array([4800, 5800, 5700])

# Resolver el sistema de ecuaciones Ax = b usando la función linalg.solve de NumPy
solucion = np.linalg.solve(A, b)

# Mostrar los resultados
print("Metros cúbicos a extraer de cada cantera:")
print(f"Cantera 1: {solucion[0]:.2f} m³")
print(f"Cantera 2: {solucion[1]:.2f} m³")
print(f"Cantera 3: {solucion[2]:.2f} m³")
