#np.split() divides an array into equal-sized parts.

import numpy as np

arr = np.array([10, 20, 30, 40, 50, 60])

a, b, c = np.split(arr, 3)

print(a)
print(b)
print(c)
