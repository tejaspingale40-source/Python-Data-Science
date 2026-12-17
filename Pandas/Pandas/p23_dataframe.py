#Removing a Column and Renaming a Column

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
df = df.drop("Name", axis=1) 
print(df)
df = df.rename(columns={"Marks": "Total_Marks"})
print(df)






