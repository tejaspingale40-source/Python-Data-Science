# Reading a text File

import pandas as pd

df = pd.read_csv(
    "students.txt",
    names=["Name", "Marks", "City"]
)

print(df)

