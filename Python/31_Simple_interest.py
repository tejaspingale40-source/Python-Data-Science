p=float(input("Enter Principal Amount: "))
r=float(input("Enter Rate of Interest: "))
t=float(input("Enter Time: "))
si = (p*r*t)/100
print("Simple Interest is: ", si)
print("Amount is: ", p+si)
one_year_interest = si/t
print("one year interest is: ", one_year_interest)
one_month_interest = one_year_interest/12
print("one month interest is: ", one_month_interest)

