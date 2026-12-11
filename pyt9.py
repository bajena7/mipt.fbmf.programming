import numpy as np
import matplotlib.pyplot as plt

x = np.arange(-10, 10, 0.01)

formula = input("Введите функцию: ")
y = eval(formula)

with plt.xkcd():
    plt.plot(x, y)
    plt.grid()
    plt.title(formula)
    plt.show()
