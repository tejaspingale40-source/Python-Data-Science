# Splitting 2-D Arrays
# np.vsplit() – Vertical Split : It splits an array row-wise.

import numpy as np


arr = np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120]
])

result = np.vsplit(arr, 3)

print(result)
