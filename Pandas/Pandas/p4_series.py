#Accessing Series Using Named Index
import pandas as pd
marks = pd.Series(
    [75, 88, 62, 95],
    index=["Amit", "Sneha", "Rahul", "Priya"]
)

print(marks["Sneha"])
