#np.where() can also be used to select or replace values.


import numpy as np

arr = np.array([10, 20, 30, 40, 50])

result = np.where(arr > 30, 100, arr)

print(result)
