import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv("sales_data.csv")
df["Sales"]=df["Quantity"]*df["UnitPrice"]
totals=df.groupby("Region")["Sales"].sum()
bars=plt.bar(totals.index,totals.values)

plt.title("Monthly sales trend")
plt.xlabel("Month")
plt.ylabel("Sales (₹)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()