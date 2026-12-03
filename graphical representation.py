
import numpy as np
import matplotlib.pyplot as plt

n = np.arange(0, 5)
x = np.array([0, 1, 2, 3, 4])

plt.stem(n, x)
plt.title("Graphical Representation")
plt.xlabel("n")
plt.ylabel("Amplitude")
plt.grid()
plt.show()
