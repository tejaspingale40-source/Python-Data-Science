#summarize and analyze data
import pandas as pd

data = {
    "Name": ["Rahul", "Amit", "Sneha", "Priya", "Neha", "Ravi"],
    "Marks": [85, 72, 91, 68, 78, 85],
    "Age": [20, 21, 20, 22, 21, 20],
    "City": ["Pune", "Solapur", "Pune", "Mumbai", "Solapur", "Pune"]
}

df = pd.DataFrame(data)
print(df) # Display all rows
print(df.head()) # Displays the first five rows.
print(df.head(3))# We can specify the number of rows:
print(df.tail()) # Displays the last five rows.
print(df.tail(2))#displays the last 2 rows.






