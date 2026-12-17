#A Series can contain different types of data.

import pandas as pd
#String Series
names = pd.Series(["Amit", "Sneha", "Rahul", "Priya"])
print(names)

#Integer Series
marks = pd.Series([75, 88, 62, 95])
print(marks)

#Float Series
percentage = pd.Series([75.5, 88.2, 62.7, 95.4])
print(percentage)
