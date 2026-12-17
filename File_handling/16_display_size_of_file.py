import os
filename= input("Enter filename (example:sample.txt)")

if os.path.exists(filename):
    print("File size :",os.path.getsize(filename),"bytes")
else:
    print("File does not exist")    