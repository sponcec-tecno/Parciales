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

h = (b-a)/N

int = h*np.sum(f)

print(f"La integral analítica es {np.sin(5)}, y la numérica dio {int}")
