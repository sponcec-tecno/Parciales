import numpy as np

# 1. Definir los límites para el tamaño aleatorio de la matriz (MxN)
# Usamos np.random.randint(bajo, alto) -> Nota: el límite alto es exclusivo, por eso sumamos 1
M = np.random.randint(2, 6 + 1)  # Filas entre 2 y 6
N = np.random.randint(2, 6 + 1)  # Columnas entre 2 y 6

# 2. Definir el rango de los números enteros dentro de la matriz
limite_inferior = -10
limite_superior = 50

# 3. Generar la matriz MxN directamente como un Array de NumPy
# Pasamos el tamaño deseado como una tupla (M, N) en el parámetro 'size'
matriz = np.random.randint(limite_inferior, limite_superior + 1, size=(M, N))


print(matriz)
#1)
aux = matriz[1::2,::2]
print(aux)
#2)
print(f"El número máximo es {np.max(aux)}.")
#3)
#sol = np.where(aux%3==0, aux)
