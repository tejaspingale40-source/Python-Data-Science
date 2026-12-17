#We can create a DataFrame using a dictionary.
import pandas as pd

data = {
    "Name": ["Amit", "Sneha", "Rahul", "Priya"],
    "Marks": [75, 88, 62, 95],
    "Attendance": [85, 92, 70, 96]
}

df = pd.DataFrame(data)

print(df)

