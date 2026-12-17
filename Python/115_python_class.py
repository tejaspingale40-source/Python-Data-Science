class student:
      def __init__(self,name,age):
         self.name=name
         self.age=age
s1=student("abc",20) 
print(s1.name)
print(s1.age)

class student1:
      def __init__(a,name,age):
         a.name=name
         a.age=age
s=student1("abc",20) 
print(s.name)
print(s.age)


class country:
     state="MH"

     def __init__(self,name,code):
          self.city1=name
          self.code=code
c1=country("Solapur",13)
c2=country("Pune",12)


print(c1.state)
print(c1.city1)
print(c2.city1)


#########################################3
class vehicle:
     def __init__(self,name):
         self.name=name

     def brand(self): 
          print("Hello, Car type is "+self.name)    
          
p1=vehicle("Benz")
p1.brand()


# create separete class define function