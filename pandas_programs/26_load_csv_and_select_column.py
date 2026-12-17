
import pandas as pd

import csv

with open ("student.csv","a",newline="",encoding="utf-8")as file:
    writer = csv.writer(file)
    writer.writerow(["ID","Name","Marks","Grade","Department"])
    writer.writerow([1,"Amit",85,'B','Copmuter_Science'])
    writer.writerow([2,"Rahul",90,'A','Copmuter_Science'])
    writer.writerow([3,"Priya",95,'A','Copmuter_Science'])
    writer.writerow([4,"Tejas",76,'B','Copmuter_Science'])
    writer.writerow([5,"Sudip",70,'B','Copmuter_Science'])
    writer.writerow([6,"Umesh",50,'C','Copmuter_Science'])

df=pd.read_csv('student.csv')
print(df[['Name','Department']])