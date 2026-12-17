n=abs(int(input("Enter a integer: ")))
if n!=0:
    count=0
    while n>0:
            count+=1
            n//=10
else:
    count=0
   
print("Number of digits:", count)