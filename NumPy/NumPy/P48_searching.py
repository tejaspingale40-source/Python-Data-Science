# Searching means finding the positions (indexes) of
# elements that satisfy a condition.
# NumPy provides the np.where() function.

import numpy as np

arr = np.array([10, 20, 30, 40, 30, 50])

result = np.where(arr == 30)

print(result)
