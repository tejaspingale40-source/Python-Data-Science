target=int(input("Enter a integer: "))
for i in range(1, 11):
    if i==target:
        print("Target found:",i)
        # break
        continue
    else:
        print("Target not found.",i)