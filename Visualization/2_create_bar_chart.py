import matplotlib.pyplot as plt

region=["North","South","East","West"]
sales=[12000,18500,34757,22000]
plt.bar(region,sales)
plt.title("Sales By region")
plt.xlabel("Region")
plt.ylabel("Sales (₹)")

plt.show()