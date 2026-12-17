# Error Bar
import matplotlib.pyplot as plt

subjects = ["C", "C++", "Python", "Java"]
average_marks = [70, 75, 85, 80]
error = [5, 4, 3, 6]

plt.errorbar(subjects, average_marks, yerr=error,
             fmt='s')

plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.title("Average Marks with Error")

plt.show()
#Common fmt symbols
#'o'    Circle   '^' Triangle  's'    Square    '*' Star



