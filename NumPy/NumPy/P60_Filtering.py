#Values greater than 20 AND less than 50

import numpy as np

arr = np.array([10, 20, 30, 40, 50, 60])

filtered = arr[(arr > 20) & (arr < 50)]

print(filtered)
