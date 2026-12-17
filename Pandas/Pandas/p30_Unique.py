# Unique
import pandas as pd

data = {
    "Name": ["Rahul", "Amit", "Sneha", "Priya", "Neha", "Ravi"],
    "Marks": [85, 72, 91, 68, 78, 85],
    "Age": [20, 21, 20, 22, 21, 20],
    "City": ["Pune", "Solapur", "Pune", "Mumbai", "Solapur", "Pune"]
}

df = pd.DataFrame(data)
#The unique() function returns all unique values.
print(df["City"].unique())
#The nunique() function returns the number of unique values.
print(df["City"].nunique()) 
#The value_counts() function tells us how many times
#each value occurs.
print(df["City"].value_counts())
#Unique Values in the Entire DataFrame
print(df.nunique())


