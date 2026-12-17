# Different Separators

import pandas as pd

df = pd.read_csv(
    "students2.txt",
    sep="|",
    names=["Name", "Marks", "City"]
)


print(df)

