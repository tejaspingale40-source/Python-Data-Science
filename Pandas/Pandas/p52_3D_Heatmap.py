# 3d Heatmap
import seaborn as sns
import matplotlib.pyplot as plt

data = [
    [80, 75, 90],
    [70, 85, 88],
    [90, 80, 95]
]

sns.heatmap(data, annot=True)

plt.title("Student Marks Heatmap")

plt.show()
annot=True
sns.heatmap(data, annot=True)




