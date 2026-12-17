#Filtering DataFrame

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
result = df[df["Marks"] > 80]

print(result)



