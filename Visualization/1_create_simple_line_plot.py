import matplotlib.pyplot as plt

months=["Jan","Feb","Mar","Apr","May","Jun"]
sales=[12000,18500,6000,22000,24500,27000]
plt.plot(months,sales,marker="o")
plt.title("Month sales")
plt.xlabel("Month")
plt.ylabel("sales (₹)")
plt.grid(True)
plt.show()