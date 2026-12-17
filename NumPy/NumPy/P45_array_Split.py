# np.array_split() is similar to np.split(),
# but it can divide an array into unequal parts.

import numpy as np

arr = np.array([10, 20, 30, 40, 50])

result = np.array_split(arr, 3)

print(result)
