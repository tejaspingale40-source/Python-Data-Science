import csv

with open ("student.csv","w",newline="",encoding="utf-8")as file:
    writer = csv.writer(file)
    writer.writerow(["ID","name","Marks"])
    writer.writerow([1,"Amit",85])
    writer.writerow([2,"Rahul",90])
    writer.writerow([3,"Priya",95])

print("student.csv created successfully.")