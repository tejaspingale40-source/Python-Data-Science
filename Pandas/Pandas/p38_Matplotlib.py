#Bar Chart
import matplotlib.pyplot as plt

courses = ["BCA", "B.Sc ECS", "MCA", "M.Sc CS"]
students = [120, 80, 60, 25]

plt.bar(courses, students)

plt.xlabel("Courses")
plt.ylabel("Number of Students")
plt.title("Students in Different Courses")

plt.show()
plt.bar()
