import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv("sales_data.csv")
df["Date"]=pd.to_datetime(df["Date"])
df["Sales"]=df["Quantity"]*df["UnitPrice"]
monthly=df.groupby(df["Date"].dt.to_period("M"))["Sales"].sum()
monthly.index=monthly.index.astype(str)

monthly.plot(kind="line",marker="o")
plt.title("Monthly sales trend")
plt.xlabel("Month")
plt.ylabel("Sales (₹)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()