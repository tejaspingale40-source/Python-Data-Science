  # CatPlot with Bar Chart
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = {
    "Course": ["BCA", "BCA", "BCA",
               "MCA", "MCA", "MCA",
               "B.Sc", "B.Sc", "B.Sc"],
    "Marks": [75, 85, 80, 70, 78, 82, 65, 72, 76]
}

df = pd.DataFrame(data)

sns.catplot(data=df, x="Course", y="Marks", kind="bar")

plt.title("Average Marks by Course")
plt.show()


