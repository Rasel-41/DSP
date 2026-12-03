import numpy as np
import matplotlib.pyplot as plt

n = np.arange(0, 11)

a = 0.5

x = a ** n

plt.stem(n, x)
plt.title("Exponential Signal")
plt.grid()
plt.show()