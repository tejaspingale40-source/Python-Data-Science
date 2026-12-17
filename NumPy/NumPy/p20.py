#Slicing a 2-D Array

#For a two-dimensional array, slicing can be performed on rows and columns.

# array[row_start:row_stop, column_start:column_stop]

import numpy as np

arr = np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120]
])

print(arr[0:2, 1:3])
