
import numpy as np
import matplotlib.pyplot as plt

# Recursive FFT Function
def FFT(x):

    N = len(x)

    if N == 1:
        return x

    # Even and Odd samples
    even = FFT(x[0::2])
    odd = FFT(x[1::2])

    X = np.zeros(N, dtype=complex)

    for k in range(N // 2):

        w = np.exp(-1j * 2 * np.pi * k / N)

        X[k] = even[k] + w * odd[k]
        X[k + N//2] = even[k] - w * odd[k]

    return X


# Input Signal
x = np.array([1, 2, 3, 4])

N = len(x)

# FFT Calculation
X = FFT(x)

# Magnitude
magnitude = np.abs(X)

# Phase
phase = np.angle(X, deg=True)

print("FFT Result:", X)
print("Magnitude:", magnitude)
print("Phase:", phase)

# Sample positions
n = np.arange(N)

# Plot Graphs
plt.subplot(3, 1, 1)
plt.stem(n, x)
plt.title("Input Signal")
plt.grid()

plt.subplot(3, 1, 2)
plt.stem(n, magnitude)
plt.title("FFT Magnitude")
plt.grid()

plt.subplot(3, 1, 3)
plt.stem(n, phase)
plt.title("FFT Phase")
plt.xlabel("Frequency Index")
plt.grid()

plt.tight_layout()
plt.show()
