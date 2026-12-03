
import numpy as np
import matplotlib.pyplot as plt

n = np.arange(0, 5)
x = np.array([1, 2, 3, 4, 5])

k = 2

plt.subplot(3, 1, 1)
plt.stem(n, x)
plt.title("Original Signal")
plt.grid()

plt.subplot(3, 1, 2)
plt.stem(n+k, x)
plt.title("Time Delay")
plt.grid()

plt.subplot(3, 1, 3)
plt.stem(n-k, x)
plt.title("Time Advance")
plt.grid()

plt.tight_layout()
plt.show()
