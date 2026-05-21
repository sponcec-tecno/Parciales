import matplotlib.pylab as plt
import numpy as np

datos = np.genfromtxt('out.dat', delimiter=',')


fig, ax = plt.subplots()
ax.plot(datos[1:,0], datos[1:,1])
ax.set_xlabel("Tiempo")
ax.set_ylabel("Posición")
ax.set_title("Posición en función del tiempo")
plt.savefig("PonceSamuel_plot_E2.png")
plt.close()
