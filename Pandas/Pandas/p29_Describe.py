#Individual Statistical Functions
import pandas as pd

data = {
    "Name": ["Rahul", "Amit", "Sneha", "Priya", "Neha", "Ravi"],
    "Marks": [85, 72, 91, 68, 78, 85],
    "Age": [20, 21, 20, 22, 21, 20],
    "City": ["Pune", "Solapur", "Pune", "Mumbai", "Solapur", "Pune"]
}

df = pd.DataFrame(data)
print(df["Marks"].count())
print(df["Marks"].sum())
print(df["Marks"].mean())
print(df["Marks"].median())
print(df["Marks"].min())
print(df["Marks"].max())
print(df["Marks"].std())
print(df["Marks"].var())







