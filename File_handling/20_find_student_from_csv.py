import csv
search_name=input("enter student name to search :").strip().lower()
found=False

with open("student.csv", "r", newline="", encoding="utf-8") as file:
    reader=csv.DictReader(file)
    for row in reader:
        if row ["name"].strip().lower()==search_name:
            print("Student not found ")
            print("ID:",row["ID"])
            print("Name:",row["name"])
            print("Marks:",row["Marks"])
            found=True
        if not found:
            print("Student not found.")    