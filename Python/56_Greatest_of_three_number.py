a=float(input("Enter first number: "))
b=float(input("Enter second number: "))
c=float(input("Enter third number: "))
if a>=b:
    if a>=c:
        greatest=a
    else:
        greatest=c
else:
    if b>=c:
        greatest=b
    else:
        greatest=c
print("The greatest number is",greatest)                    