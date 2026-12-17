#String Data Type
import numpy as np

arr = np.array(["C", "Python", "Java"])

print(arr)
print(arr.dtype)

'''

In Python/NumPy, <U6 is a Unicode string data type.
U → Unicode string
6 → maximum length of 6 characters
Why <U6?
"Python" has 6 characters
"Java" has 4
"C" has 1
NumPy chooses a Unicode string type that can
hold up to 6 characters for all elements.

'''
