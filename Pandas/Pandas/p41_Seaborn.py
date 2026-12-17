import seaborn as sns
import matplotlib.pyplot as plt

courses = ["BCA", "B.Sc ECS", "MCA", "M.Sc CS"]
students = [120, 80, 60, 25]

sns.barplot(x=courses, y=students)

plt.xlabel("Courses")
plt.ylabel("Students")
plt.title("Students by Course")

plt.show()


