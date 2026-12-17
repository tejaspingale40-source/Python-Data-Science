name = input("Enter Student Name: ")
roll_no = input("Enter Roll Number: ")


subjects = ["Python", "Java", "DBMS", "Statistics", "English"]

marks = []
for subject in subjects:
    mark = int(input(f"Enter {subject} Marks: "))
    marks.append(mark)


total = sum(marks)
percentage = total / 5


if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 40:
    grade = "D"
else:
    grade = "Fail"


with open("marksheet.txt", "w") as file:
    file.write("********** STUDENT MARKSHEET **********\n")
    file.write(f"Student Name:{name}\n")
    file.write(f"Roll Number:{roll_no}\n")
    file.write("---------------------------------------\n")

    for i in range(len(subjects)):
        file.write(f"{subjects[i]}: {marks[i]}\n")

    file.write("----------------------------------------\n")
    file.write(f"Total Marks: {total}/500\n")
    file.write(f"Percentage: {percentage}%\n")
    file.write(f"Grade: {grade}\n")


print("\nMarksheet Generated Successfully!\n")

with open("marksheet.txt", "r") as file:
    print(file.read())
