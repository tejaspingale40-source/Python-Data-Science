import matplotlib.pyplot as plt

region=["North","South","East","West"]
retail=[12,15,10,14]
corporate=[8,12,7,9]
plt.bar(region,retail,label="Retail")
plt.bar(region,corporate,label="Corporate")
plt.title("Sales By region and customer type")
plt.xlabel("Region")
plt.ylabel("Sales (thousand)")
for x, y in zip(months, north): plt.annotate(str(y), (x, y), xytext=(0, 8), textcoords="offset points", ha="center")
for x, y in zip(months, south): plt.annotate(str(y), (x, y), xytext=(0, 8), textcoords="offset points", ha="center")
plt.show()