# Value Counts
import pandas as pd

data = {
    "Name": ["Rahul", "Amit", "Sneha", "Priya", "Neha", "Ravi"],
    "Marks": [85, 72, 91, 68, 78, 85],
    "Age": [20, 21, 20, 22, 21, 20],
    "City": ["Pune", "Solapur", "Pune", "Mumbai", "Solapur", "Pune"]
}

df = pd.DataFrame(data)
#The value_counts() function is used to count
#how many times each unique value occurs in a column.
print(df["City"].value_counts())
#Value Counts for Marks
print(df["Marks"].value_counts())
#Sorting Value Counts
print(df["City"].value_counts().sort_index())
#Membership means checking whether a particular
#value exists in a Series or column.
print(df["City"].isin(["Pune"]))
#Selecting Rows Using isin()
#print(df[df["City"].isin(["Pune"])])
#Membership with Multiple Values
print(df[df["City"].isin(["Pune", "Solapur"])])
