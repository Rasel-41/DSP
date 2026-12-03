
import numpy as np
import matplotlib.pyplot as plt

# Input Signals
x = np.array([1, 2, 3])
h = np.array([1, 2, 1])

# Cross-Correlation
y = np.correlate(x, h, mode='full')

print("Cross-Correlation:", y)

# Sample positions
n1 = np.arange(len(x))
n2 = np.arange(len(h))
n3 = np.arange(-(len(h)-1), len(x))

# Plot
plt.subplot(3, 1, 1)
plt.stem(n1, x)
plt.title("Input Signal x[n]")
plt.grid()

plt.subplot(3, 1, 2)
plt.stem(n2, h)
plt.title("Input Signal h[n]")
plt.grid()

plt.subplot(3, 1, 3)
plt.stem(n3, y)
plt.title("Cross-Correlation Output")
plt.xlabel("Lag")
plt.grid()

plt.tight_layout()
plt.show()
