#NumPy Copy

import numpy as np

arr = np.array([10, 20, 30, 40])

copy_arr = arr.copy()

copy_arr[0] = 100

print("Original Array:", arr)
print("Copy Array:", copy_arr)
