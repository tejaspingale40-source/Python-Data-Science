import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv("sales_data.csv")
df["Sales"]=df["Quantity"]*df["UnitPrice"]
totals=df.groupby("Category")["Sales"].sum()
totals.plot(kind="bar")
plt.title("total sale by category ")
plt.xlabel("Category")
plt.ylabel("Sales (₹)")
plt.tight_layout()
plt.show()