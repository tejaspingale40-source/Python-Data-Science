#We can also create a DataFrame using a list of lists.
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

print(df["Name"])
print(df["Marks"])
#We can access more than one column.
print(df[["Name", "Marks"]])

