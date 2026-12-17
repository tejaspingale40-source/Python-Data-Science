#Filtering a Series
import pandas as pd

marks = pd.Series([75, 88, 62, 95])

print(marks[marks > 80])
