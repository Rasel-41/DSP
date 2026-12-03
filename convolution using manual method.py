
import numpy as np
import matplotlib.pyplot as plt

# Input signals
x = np.array([1, 2, 3])
h = np.array([1, 2, 1])

# Length
N = len(x)
M = len(h)

# Manual Convolution
y = np.zeros(N + M - 1)

for i in range(N):
    for j in range(M):
        y[i+j] = y[i+j] + x[i] * h[j]

print("Input Signal x:", x)
print("Input Signal h:", h)
print("Convolution:", y)

# Sample positions
n1 = np.arange(len(x))
n2 = np.arange(len(h))
n3 = np.arange(len(y))

# Plot input and output signals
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
plt.title("Linear Convolution Output")
plt.grid()

plt.tight_layout()
plt.show()
