import numpy as np
import matplotlib.pylab as plt

a = 0.0
b = 5.0
N = 500
x = np.linspace(a, b, N)

def fun(a):
	return np.cos(a)

f = fun(x)

fig, ax = plt.subplots()
ax.plot(x, f)
ax.set_title("Función a derivar")
#plt.savefig("image.png")
plt.close()



h = (b-a)/(N-1)
central = (fun(x[2:])-fun(x[:-2]))/(2*h)



fig, ax = plt.subplots()
ax.plot(x, f, label="Analítica", color="blue")
ax.plot(x[1:-1], central, label="Derivada", color="red")
ax.set_title("Función y su derivada")
plt.legend()
plt.savefig("PonceSamuel_graE1.png")
plt.close()
