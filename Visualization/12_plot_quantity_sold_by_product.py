import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv("sales_data.csv")
quantity=df.groupby("Product")["Quantity"].sum().sort_values(ascending=False)
quantity.plot(kind="bar")
plt.title("total Quantity sold by product ")
plt.xlabel("Product")
plt.ylabel("Quantity")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()