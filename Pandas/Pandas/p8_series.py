#Adding a Value to a Series
import pandas as pd
marks = pd.Series([75, 88, 62])

marks[3] = 95

print(marks)
