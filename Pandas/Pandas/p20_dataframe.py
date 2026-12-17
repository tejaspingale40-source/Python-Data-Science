
import pandas as pd

data = [
    [1, "Amit", 75],
    [2, "Sneha", 88],
    [3, "Rahul", 62],
    [4, "Priya", 95]
]
df = pd.DataFrame(
    data,
    columns=["Roll No", "Name", "Marks"]
)
print(df.shape) #Finding Number of Rows and Columns
print(df.columns)#Displaying Column Names
print(df.head(1)) #Displaying First Rows
print(df.tail(1))#Displaying Last Rows




