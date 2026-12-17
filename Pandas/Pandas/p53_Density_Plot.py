# Density Plot
import seaborn as sns
import matplotlib.pyplot as plt

marks = [45, 50, 52, 55, 58, 60, 62, 65,
         68, 70, 72, 75, 78, 80, 82, 85,
         88, 90, 92, 95]

sns.kdeplot(marks)

plt.xlabel("Marks")
plt.ylabel("Density")
plt.title("Density Plot of Student Marks")

plt.show()


