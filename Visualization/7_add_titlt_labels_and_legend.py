import matplotlib.pyplot as plt

months=["Jan","Feb","Mar","Apr"]
north=[10,14,13,18]
south=[8,11,15,17]
plt.plot(months,north,marker="o",label="North")
plt.plot(months,south,marker="o",label="South")
plt.title("Regional Monthly sales")
plt.xlabel("Month")
plt.ylabel("sales (thousand)")
plt.legend()
plt.annotate()
plt.show()