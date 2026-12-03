
import numpy as np
import matplotlib.pyplot as plt

# Input Signals
x = np.array([1, 2, 3])
h = np.array([1, 2, 1])

N = len(x)
M = len(h)

# Reverse h
h_reverse = h[::-1]

# Manual Cross-Correlation
y = np.zeros(N + M - 1)

for i in range(N):
    for j in range(M):
        y[i+j] = y[i+j] + x[i] * h_reverse[j]

print("Cross-Correlation:", y)

# Sample positions
n1 = np.arange(len(x))
n2 = np.arange(len(h))
n3 = np.arange(-(M-1), N)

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
plt.title("Manual Cross-Correlation")
plt.xlabel("Lag")
plt.grid()

plt.tight_layout()
plt.show()
