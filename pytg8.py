import numpy as np
import matplotlib.pyplot as plt

x = np.arange(-100, 100, 0.01)

a = 1 + np.tan(1 / (1 + np.sin(x)**2))
b = x**2 + 1

y = np.log(b) / np.log(a) * np.exp(-np.abs(x) / 10)

plt.plot(x, y)
plt.grid()
plt.show()
