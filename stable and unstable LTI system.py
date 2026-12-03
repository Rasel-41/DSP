
import numpy as np
import matplotlib.pyplot as plt

# Impulse Response
h1 = np.array([1, 0.5, 0.25, 0.125, 0.0625])
h2 = np.array([1, 2, 4, 8, 16])

# Stability Check
s1 = np.sum(np.abs(h1))
s2 = np.sum(np.abs(h2))

print("Stable System Sum:", s1)
print("Unstable System Sum:", s2)

if s1 < np.inf:
    print("System 1 is Stable")
else:
    print("System 1 is Unstable")

if s2 < np.inf:
    print("System 2 is Stable")
else:
    print("System 2 is Unstable")

# Sample positions
n = np.arange(len(h1))

# Plot Graphs
plt.subplot(2, 1, 1)
plt.stem(n, h1)
plt.title("Stable System")
plt.xlabel("n")
plt.ylabel("h[n]")
plt.grid()

plt.subplot(2, 1, 2)
plt.stem(n, h2)
plt.title("Unstable System")
plt.xlabel("n")
plt.ylabel("h[n]")
plt.grid()

plt.tight_layout()
plt.show()
