import matplotlib.pyplot as plt

hours=[1,2,2.5,3,4,4.5,5,6]
marks=[32,42,48,55,65,68,75,88]
plt.scatter(hours,marks)

plt.title("Study hours vs marks")
plt.xlabel("Study hours")
plt.ylabel("Marks")

plt.show()