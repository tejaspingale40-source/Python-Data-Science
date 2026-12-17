# A subplot allows us to display multiple graphs in one window.
import matplotlib.pyplot as plt

subjects = ["C", "C++", "Python", "Java"]
marks = [70, 75, 85, 90]

plt.subplot(2, 2, 1)
plt.plot(subjects, marks)
plt.title("Line Chart")

plt.subplot(2, 2, 2)
plt.bar(subjects, marks)
plt.title("Bar Chart")

plt.subplot(2, 2, 3)
plt.scatter(subjects, marks)
plt.title("Scatter Chart")

plt.subplot(2, 2, 4)
plt.pie(marks, labels=subjects)
plt.title("Pie Chart")

plt.tight_layout()
plt.show()




