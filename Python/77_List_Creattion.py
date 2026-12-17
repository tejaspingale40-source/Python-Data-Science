numbers=[10,20,30,40,50]
print("The numbers in the list are:",numbers)


# square brackets [] are used to create a list in python.
# A list is a collection of items which can be of different data types.
# Lists are mutable, meaning you can change their content without changing their identity.

a=[1,2,3,4,5]
b=['apple','banana','cherry']
c=[1,'apple',2.5,True]
print(a)
print(b)
print(c)

# to find the length of a list, we can use the len() function.
print("length of list a is:",len(a))
print("length of list b is:",len(b))
print("length of list c is:",len(c))
print("a: ",len(a),'\nb: ',len(b),'\nc: ',len(c))

print(a[2])

print("a: ",type(a),'\nb: ',type(b),'\nc: ',type(c))