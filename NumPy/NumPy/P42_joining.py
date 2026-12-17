#np.vstack() joins arrays vertically, meaning one above another.

import numpy as np

arr1 = np.array([10, 20, 30])
arr2 = np.array([40, 50, 60])

result = np.vstack((arr1, arr2))

print(result)
