#Example 2: Find even numbers

import numpy as np

arr = np.array([10, 15, 20, 25, 30, 35])

result = np.where(arr % 2 == 0)

print(result)
