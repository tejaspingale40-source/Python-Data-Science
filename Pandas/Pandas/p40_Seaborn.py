#Line Plot Using Seaborn
import seaborn as sns
import matplotlib.pyplot as plt

subjects = ["C", "C++", "Python", "Java", "DBMS"]
marks = [70, 75, 85, 80, 90]

sns.lineplot(x=subjects, y=marks)

plt.title("Student Marks")
plt.show()


