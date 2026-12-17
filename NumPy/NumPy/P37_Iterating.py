#To access every individual element, we can use nested loops.
import numpy as np
arr = np.array([
    [10, 20, 30],
    [40, 50, 60]
])
for row in arr:
    for x in row:
        print(x)
