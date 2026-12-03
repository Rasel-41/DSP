
import numpy as np
import matplotlib.pyplot as plt

# Input Signal
x = np.array([1, 2, 3, 4, 5, 6])

N = len(x)

# Output Signal
y = np.zeros(N)

# Difference Equation
for n in range(N):
    if n == 0:
        y[n] = x[n]
    else:
        y[n] = x[n] + 0.5 * y[n-1]

print("Input Signal:", x)
print("Output Signal:", y)

# Unit Impulse
impulse = np.zeros(N)
impulse[0] = 1

# Impulse Response
h = np.zeros(N)

for n in range(N):
    if n == 0:
        h[n] = impulse[n]
    else:
        h[n] = impulse[n] + 0.5 * h[n-1]

print("Impulse Response:", h)

# Sample positions
n = np.arange(N)

# Plot Graphs
plt.subplot(3, 1, 1)
plt.stem(n, x)
plt.title("Input Signal")
plt.grid()

plt.subplot(3, 1, 2)
plt.stem(n, y)
plt.title("Output Signal")
plt.grid()

plt.subplot(3, 1, 3)
plt.stem(n, h)
plt.title("Impulse Response")
plt.xlabel("n")
plt.grid()

plt.tight_layout()
plt.show()
