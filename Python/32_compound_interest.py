p=float(input("Enter Principal Amount: "))
r=float(input("Enter Rate of Interest: "))
t=float(input("Enter Time: "))
amount = p*(1+r/100)**t
print("Amount is: ", amount)