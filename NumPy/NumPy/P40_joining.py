import numpy as np

arr1 = np.array([
    [10, 20],
    [30, 40]
])

arr2 = np.array([
    [50, 60],
    [70, 80]
])
#Joining along rows: axis=0
arr = np.concatenate((arr1, arr2), axis=0)

print(arr)

