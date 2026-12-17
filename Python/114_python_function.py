runprogram=int(input("enter no of pgm: "))

if runprogram==1:

 class Car:
    brand="volkswagon"
    color="blue"

 c1=Car()
 print(c1.brand,c1.color)  

elif runprogram==2:
  class student:
       def display(self):
           print("this is a student object")

  s=student()
  s.display


elif runprogram==3:
   class student:
      def __init__(self,name,age):
         self.name=name
         self.age=age
         
   s1=student("abc",20)     


else:
  print("invalid pgm no")
