import matplotlib.pyplot as plt

Products=["Keyboard","Mouse","Monitor","Chair"]
Quntity=[14,29,4,8]
plt.barh(Products,Quntity)

plt.title("Quantity sold by product")
plt.xlabel("Quantity")
plt.ylabel("Product")

plt.show()