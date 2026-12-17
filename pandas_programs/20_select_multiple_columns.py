

import pandas as pd

import csv

with open ("student.csv","a",newline="",encoding="utf-8")as file:
    writer = csv.writer(file)
    writer.writerow(["ID","Name","Marks","Grade"])
    writer.writerow([1,"Amit",85,'B'])
    writer.writerow([2,"Rahul",90,'A'])
    writer.writerow([3,"Priya",95,'A'])
    writer.writerow([4,"Tejas",76,'B'])
    writer.writerow([5,"Sudip",70,'B'])
    writer.writerow([6,"Umesh",50,'C'])
    
df=pd.read_csv('student.csv')
print(df[['Name','Marks','Grade']])