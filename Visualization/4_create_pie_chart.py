import matplotlib.pyplot as plt

Categories=["Electronics","Furniture","Satationery"]
Sales=[45000,32000,12000]
plt.pie(Sales, labels=Categories, autopct="%1.1f%%",startangle=90)

plt.title("Sales shared by Category")

plt.axis("equal")
plt.show()