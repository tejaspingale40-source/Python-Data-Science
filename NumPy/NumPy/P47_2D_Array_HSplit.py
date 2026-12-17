# Splitting 2-D Arrays
# np.hsplit() – Horizontal Split : It splits an array column-wise.

import numpy as np


arr = np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120]
])

result = np.hsplit(arr, 2)

print(result)
