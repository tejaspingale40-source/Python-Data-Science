#A very useful way of creating a Series is using a dictionary.
import pandas as pd

marks = {
    "Amit": 75,
    "Sneha": 88,
    "Rahul": 62,
    "Priya": 95
}

s = pd.Series(marks)

print(s)
