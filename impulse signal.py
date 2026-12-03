import numpy as np
import matplotlib.pyplot as plt

n = np.arange(-5, 6)

x = np.where(n == 0, 1, 0)

plt.stem(n, x)
plt.title("Impulse Signal")
plt.grid()
plt.show()