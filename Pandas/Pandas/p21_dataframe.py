#Basic Statistical Operations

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
print(df["Marks"].sum())
print(df["Marks"].mean())
print(df["Marks"].max())
print(df["Marks"].min())
print(df["Marks"].count())





