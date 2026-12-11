import numpy as np
import matplotlib.pyplot as plt

x = np.arange(-2, 2, 0.0001)
y = np.zeros(len(x))

a = 0.5
b = 13

for n in range(10):
    y = y + a**n * np.cos(b**n * np.pi * x)

plt.plot(x, y)
plt.title("Функция Вейерштрасса")
plt.grid()
plt.show()
