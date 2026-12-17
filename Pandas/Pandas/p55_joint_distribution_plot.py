#Joint Distribution Plot
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = {
    "StudyHours": [1, 2, 3, 4, 5, 6, 7],
    "Marks": [45, 50, 55, 65, 70, 80, 90]
}

df = pd.DataFrame(data)

sns.jointplot(
    data=df,
    x="StudyHours",
    y="Marks"
)

plt.show()
