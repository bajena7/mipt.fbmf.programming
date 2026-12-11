
import numpy as np
import matplotlib.pyplot as plt

x = np.arange(-4, 5, 0.01)
y = x**2 - x - 6

plt.plot(x, y)
plt.axhline(0, color="black")
plt.axvline(0, color="black")
plt.grid()
plt.show()
