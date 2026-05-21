import random
import matplotlib.pyplot as plt


# 1. Generar los lados del rectángulo lx y ly
# Definimos un rango razonable para el tamaño del rectángulo (por ejemplo, entre 5 y 20)
lx = random.uniform(5.0, 20.0)
ly = random.uniform(5.0, 20.0)

# 2. Generar el centro (cx, cy) de tal manera que esté DENTRO del rectángulo
# El límite en X es [-lx/2, lx/2] y en Y es [-ly/2, ly/2]
cx = random.uniform(-lx / 2, lx / 2)
cy = random.uniform(-ly / 2, ly / 2)

d_x = (lx/2)-abs(cx)
d_y = (ly/2)-abs(cy)

if (d_x==d_y):
	r = d_x
elif (d_x<d_y):
	r = d_x
else:
	r = d_y

fig, ax = plt.subplots()

# Dibujar el rectángulo centrado en (0,0)
# Rectangle pide: (coordenada_x_inferior_izquierda, coordenada_y_inferior_izquierda), ancho, alto
x_min = -lx / 2
y_min = -ly / 2
rectangulo = plt.Rectangle((x_min, y_min), lx, ly, edgecolor='blue', facecolor='none', lw=2, label='Rectángulo')
ax.add_patch(rectangulo)

# Dibujar el círculo con el centro y el radio calculado
circulo = plt.Circle((cx, cy), r, edgecolor='red', facecolor='none', lw=2, label='Círculo Máximo')
ax.add_patch(circulo)

# Dibujar el punto central para visualizarlo mejor
ax.plot(cx, cy, 'go', label='Centro (cx, cy)')

# Ajustes de la gráfica para que no se deforme y se vea centrada
limite_x = (lx / 2) + 2
limite_y = (ly / 2) + 2
ax.set_xlim(-limite_x, limite_x)
ax.set_ylim(-limite_y, limite_y)
ax.set_aspect('equal') # Importante para que el círculo no parezca un óvalo
ax.grid(True, linestyle='--')
ax.legend()
ax.set_title("Visualización del Ejercicio")

# Guardar la gráfica sin mostrarla en pantalla (según las instrucciones)
# Recuerda cambiar 'ApellidoNombre' por tus datos reales
plt.savefig('PonceSamuel_plot_E3.png', bbox_inches='tight')

# Cerramos la figura para liberar memoria
plt.close()
