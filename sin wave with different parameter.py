
import numpy as np
import matplotlib.pyplot as plt

t = np.arange(0, 1, 0.001)

# Amplitude Variation
x1 = 1 * np.sin(2 * np.pi * 5 * t)
x2 = 2 * np.sin(2 * np.pi * 5 * t)
x3 = 3 * np.sin(2 * np.pi * 5 * t)



plt.subplot(3, 1, 1)
plt.xlim(0,1)
plt.plot(t, x1, label="A=1")
plt.plot(t, x2, label="A=2")
plt.plot(t, x3, label="A=3")
plt.title("Amplitude Variation")
plt.xlabel("Time")
plt.ylabel("Amplitude")
plt.legend()
plt.grid()

# Frequency Variation
x1 = 1 * np.sin(2 * np.pi * 2 * t)
x2 = 1 * np.sin(2 * np.pi * 5 * t)
x3 = 1 * np.sin(2 * np.pi * 10 * t)

plt.subplot(3, 1, 2)
plt.xlim(0,1)
plt.plot(t, x1, label="f=2 Hz")
plt.plot(t, x2, label="f=5 Hz")
plt.plot(t, x3, label="f=10 Hz")
plt.title("Frequency Variation")
plt.xlabel("Time")
plt.ylabel("Amplitude")
plt.legend()
plt.grid()

# Phase Variation
x1 = 1 * np.sin(2 * np.pi * 5 * t)
x2 = 1 * np.sin(2 * np.pi * 5 * t + np.pi/2)
x3 = 1 * np.sin(2 * np.pi * 5 * t + np.pi)

plt.subplot(3, 1, 3)
plt.xlim(0,1)
plt.plot(t, x1, label="Phase=0")
plt.plot(t, x2, label="Phase=90 degree")
plt.plot(t, x3, label="Phase=180 degree")
plt.title("Phase Variation")
plt.xlabel("Time")
plt.ylabel("Amplitude")
plt.legend()
plt.grid()

plt.tight_layout()
plt.show()
