# Writing to  CSV File

import pandas as pd

data = {
    "Name": ["Rahul", "Amit", "Sneha", "Priya", "Neha", "Ravi"],
    "Marks": [85, 72, 91, 68, 78, 85],
    "City": ["Pune", "Solapur","Pune","Mumbai","Solapur","Pune"]
}

df = pd.DataFrame(data)

df.to_csv("students_new.csv")
#Avoid Writing the Index
df.to_csv("students_new.csv", index=False)

print("students_new file created successfully...")
