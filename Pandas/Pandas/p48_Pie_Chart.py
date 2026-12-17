# Pie Chart
import matplotlib.pyplot as plt

courses = ["BCA", "B.Sc ECS", "MCA", "M.Sc CS"]
students = [120, 80, 60, 25]

plt.pie(students, labels=courses, autopct='%1.1f%%')

plt.title("Students in Different Courses")

plt.show()



