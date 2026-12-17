#Sorting a 2-D Array
# Sorting Along an Axis
# axis=1 means sorting elements across columns in each row.
# axis=0 means sorting elements down the rows in each column.

import numpy as np

print("\nFirst 2D Array : \n")
arr = np.array([
    [30, 10, 20],
    [60, 40, 50],
    [90, 70, 80]
])

print(np.sort(arr, axis=1))   
print("\nSecond 2D Array : \n")
arr = np.array([
    [60, 50, 20],
    [30, 40, 10],
    [90, 70, 80]
])

print(np.sort(arr, axis=0))
