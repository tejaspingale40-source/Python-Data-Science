import matplotlib.pyplot as plt
import pandas as pd

months=["Jan","Feb","Mar","Apr"]
sales=[10,15,13,18]
order=[5,8,7,11]
fig, axes=plt.subplots(1,2,figsize=(10,4))
axes[0].plot(months,sales,marker="o")
axes[0].set_title("Monthly Sales")
axes[0].set_xlabel("Month")
axes[0].set_ylabel("Sales")
axes[1].bar(months,order)
axes[1].set_title("Monthly Order")
axes[1].set_xlabel("Month")
axes[1].set_ylabel("Order")


plt.tight_layout()
plt.show()