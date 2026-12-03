
import numpy as np
import matplotlib.pyplot as plt

f = 5
t = np.arange(0, 1, 0.001)

# Normal Sine Wave
x = np.sin(2 * np.pi * f * t)

# Sampling Frequency
fs1 = 10
fs2 = 50
fs3 = 5

# Sampling Time
t1 = np.arange(0, 1, 1/fs1)
t2 = np.arange(0, 1, 1/fs2)
t3 = np.arange(0, 1, 1/fs3)

# Sampled Signals
x1 = np.sin(2 * np.pi * f * t1)
x2 = np.sin(2 * np.pi * f * t2)
x3 = np.sin(2 * np.pi * f * t3)

plt.figure(figsize=(10, 8))

plt.subplot(4, 1, 1)
plt.plot(t, x)
plt.title("Normal Sine Wave")
plt.grid()

plt.subplot(4, 1, 2)
plt.plot(t, x)
plt.stem(t1, x1)
plt.title("Nyquist Rate Sampling (10 Hz)")
plt.grid()

plt.subplot(4, 1, 3)
plt.plot(t, x)
plt.stem(t2, x2)
plt.title("Oversampling (50 Hz)")
plt.grid()

plt.subplot(4, 1, 4)
plt.plot(t, x)
plt.stem(t3, x3)
plt.title("Undersampling (5 Hz)")
plt.grid()

plt.tight_layout()
plt.show()
