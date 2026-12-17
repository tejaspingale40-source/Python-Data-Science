# Sorting in Descending Order
# NumPy does not provide a direct descending=True option.
# We can use array slicing [::-1].

import numpy as np

arr = np.array([50, 20, 40, 10, 30])

result = np.sort(arr)[::-1]

print(result)
