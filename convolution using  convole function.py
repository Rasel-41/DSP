import numpy as np
import matplotlib.pyplot as plt

# Input signals
x = np.array([1, 2, 3])
h = np.array([1, 2, 1])

# Convolution
y = np.convolve(x, h)

# Sample positions
n1 = np.arange(len(x))
n2 = np.arange(len(h))
n3 = np.arange(len(y))

# Print values
print("Input Signal x[n]:", x)
print("Input Signal h[n]:", h)
print("Convolution y[n]:", y)

# Plot graphs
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
plt.title("Convolution y[n]")
plt.grid()

plt.tight_layout()
plt.show()