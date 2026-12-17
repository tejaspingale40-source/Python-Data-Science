#Performing Calculations on Series
#One major advantage of Pandas Series is that we can
#perform calculations easily.
import pandas as pd

marks = pd.Series([75, 88, 62, 95])

print("Total:", marks.sum())
print("Average:", marks.mean())
print("Maximum:", marks.max())
print("Minimum:", marks.min())
