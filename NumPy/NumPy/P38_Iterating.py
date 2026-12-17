#NumPy provides the nditer() function for efficient iteration.
import numpy as np

arr = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

for x in np.nditer(arr):
    print(x)
