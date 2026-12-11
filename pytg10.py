import numpy as np
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [0.99, 0.49, 0.35, 0.253, 0.18]

p1 = np.polyfit(x, y, 1)
p2 = np.polyfit(x, y, 2)

f1 = np.poly1d(p1)
f2 = np.poly1d(p2)

t = np.arange(1, 5.01, 0.01)

plt.errorbar(x, y, xerr=0.05, yerr=0.1,
             fmt="o", label="Измерения")

plt.plot(t, f1(t), label="Первая степень")
plt.plot(t, f2(t), label="Вторая степень")

plt.legend()
plt.grid()
plt.show()
