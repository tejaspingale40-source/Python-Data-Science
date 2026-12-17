a=float(input("Enter first number:- "))
op=input("Enter operator(+,-,*,/):- ")
b=float(input("Enter second number:- "))
if op=="+":
    print(a+b)  
elif op=="-":
    print(a-b)
elif op=="*":
    print(a*b)
elif op=="/":
    print(a/b if b!=0 else "cannot divide by zero")
else:
    print("Invalid operator")    
