Run_Program=int(input("Enter number of progaram: "))

if Run_Program==1:
    # A Set stores unique elements , duplicates values are removed
    numbers={1,2,3,4,5,6,6,43,}
    print("Created Set : ",numbers)

elif Run_Program==2:
    # set() converts a list into a set  removes duplicate values
    numbers=[10,20,30,40,20,40,10]
    number_set=set(numbers)
    print("Set reated From List :",number_set)

elif Run_Program==3:
    #split() separetes the entered values , 
    #map(int,...)convert them to integers
    Values=input("Enter number separeted by spaces: ").split()
    number_set=set(map(int,Values))
    print("Set :",number_set)

elif Run_Program==4:
    #use set() to ceate an empty set. 
    empty_set=set()
    print("Empty set :",empty_set)
    print("Data type :",type(empty_set))

elif Run_Program==5:
    fruits={"apple","banana"}
    print("Before add :",fruits)
    fruits.add("maongo")
    print("after add :",fruits)

    
