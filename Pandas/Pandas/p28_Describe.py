#Descriptive Statistics
import pandas as pd

data = {
    "Name": ["Rahul", "Amit", "Sneha", "Priya", "Neha", "Ravi"],
    "Marks": [85, 72, 91, 68, 78, 85],
    "Age": [20, 21, 20, 22, 21, 20],
    "City": ["Pune", "Solapur", "Pune", "Mumbai", "Solapur", "Pune"]
}

df = pd.DataFrame(data)
print(df.describe())
#Descriptive Statistics for a Particular Column
print(df["Marks"].describe())
#We can also use describe() for text/categorical columns.
print(df["City"].describe())


