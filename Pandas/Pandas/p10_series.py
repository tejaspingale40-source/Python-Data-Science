import pandas as pd

marks = pd.Series(
    [75, 88, 62, 95, 81],
    index=["Amit", "Sneha", "Rahul", "Priya", "Neha"]
)

print("Student Marks:")
print(marks)
print("\nAverage Marks:", marks.mean())
print("\nHighest Marks:", marks.max())
print("\nLowest Marks:", marks.min())
print("\nStudents scoring above 80:")
print(marks[marks > 80])

