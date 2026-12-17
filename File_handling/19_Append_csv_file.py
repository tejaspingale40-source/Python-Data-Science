import csv

with open("student.csv", "a", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow([4, "Sneha", 88])

    writer.writerow([5, "Akash", 92])

print("Two records appended to students.csv.")