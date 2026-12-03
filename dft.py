
import numpy as np
import matplotlib.pyplot as plt

# Input Signal
x = np.array([1, 2, 3, 4])

N = len(x)

# Manual DFT
X = np.zeros(N, dtype=complex)

for k in range(N):
    for n in range(N):
        X[k] = X[k] + x[n] * np.exp(-1j * 2 * np.pi * k * n / N)

# Magnitude
magnitude = np.abs(X)

# Phase in Degree
phase = np.angle(X, deg=True)

# Power Spectrum
power = magnitude ** 2

print("DFT:", X)
print("Magnitude:", magnitude)
print("Phase:", phase)
print("Power:", power)

# Sample positions
n = np.arange(N)
k = np.arange(N)

# Plot Graphs
plt.subplot(5, 1, 1)
plt.stem(n, x)
plt.title("Input Signal")
plt.grid()

plt.subplot(5, 1, 2)
plt.stem(k, magnitude)
plt.title("Magnitude Spectrum")
plt.grid()

plt.subplot(5, 1, 3)
plt.stem(k, phase)
plt.title("Phase Spectrum")
plt.grid()

plt.subplot(5, 1, 4)
plt.stem(k, power)
plt.title("Power Spectrum")
plt.grid()

plt.subplot(5, 1, 5)
plt.stem(k, X.real)
plt.title("Real Part of DFT")
plt.xlabel("Frequency Index k")
plt.grid()

plt.tight_layout()
plt.show()
