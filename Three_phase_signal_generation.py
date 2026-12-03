
import numpy as np
import matplotlib.pyplot as plt

f = 5
t = np.arange(0, 1, 0.001)

# Three Phase Signals
x1 = np.sin(2 * np.pi * f * t)
x2 = np.sin(2 * np.pi * f * t - 2*np.pi/3)
x3 = np.sin(2 * np.pi * f * t - 4*np.pi/3)

plt.figure(figsize=(10, 6))

plt.subplot(3, 1, 1)
plt.plot(t, x1)
plt.title("Phase A")
plt.grid()

plt.subplot(3, 1, 2)
plt.plot(t, x2)
plt.title("Phase B")
plt.grid()

plt.subplot(3, 1, 3)
plt.plot(t, x3)
plt.title("Phase C")
plt.grid()

plt.tight_layout()
plt.show()
