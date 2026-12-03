
import numpy as np

n = np.arange(0, 6)

x = 2*n + 1

print("n       x[n]")

for i in range(len(n)):
    print(n[i], "      ", x[i])
