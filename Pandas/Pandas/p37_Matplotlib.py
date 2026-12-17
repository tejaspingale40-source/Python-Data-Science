#Basic Line Plot
import matplotlib.pyplot as plt

subjects = ["C", "C++", "Python", "Java", "DBMS"]
marks = [70, 75, 85, 80, 90]

plt.plot(subjects, marks)

plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.title("Student Marks")

plt.show()
