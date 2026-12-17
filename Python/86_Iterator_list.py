cities=["Solapur","mumbai","pune","sangli"]
city=input("enter name of city: ").lower()

if city in cities:
    print("City is in List")
else:
    print("city not in list")    

##############################################################################

list2=[['a','b'],['c','d','t'],['e','f']]

for i in range(len(list2)):
    for j in range(len(list2[i])):
        print(f"Items at index [{i}][{j}]:{list2[i][j]}")