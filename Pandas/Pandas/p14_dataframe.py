#Accessing Rows using loc and iloc
#loc is used to access rows using their index label.

import pandas as pd

data = [
    [1, "Amit", 75],
    [2, "Sneha", 88],
    [3, "Rahul", 62],
    [4, "Priya", 95]
]

df = pd.DataFrame(
    data,
    columns=["Roll No", "Name", "Marks"]
)
print(df.loc[1])
#To access the second row and third column:
print(df.iloc[1, 2])

