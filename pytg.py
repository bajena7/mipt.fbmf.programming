import numpy as np

x = np.array([1, 10, 1000], dtype=float)

a = 1 + x**2
b = (1 / np.exp(np.sin(x) + 1)) / (5/4 + 1/x**15)

y = np.log(b) / np.log(a)

print(y)
