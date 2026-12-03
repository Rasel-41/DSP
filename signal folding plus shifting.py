
import numpy as np
import matplotlib.pyplot as plt

n = np.arange(0, 5)
x = np.array([1, 2, 3, 4, 5])

k = 2

n1 = -n + k

plt.subplot(2, 1, 1)
plt.stem(n, x)
plt.title("Original Signal")
plt.grid()

plt.subplot(2, 1, 2)
plt.stem(n1, x)
plt.title("Folding and Shifting")
plt.grid()

plt.tight_layout()
plt.show()
