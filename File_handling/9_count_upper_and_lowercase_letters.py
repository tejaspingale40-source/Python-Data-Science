with open ("sample.txt","r",encoding="utf-8") as file:
    data=file.read()

upper_count=0
lower_count=0

for character in data:
    if character.isupper():
        upper_count+=1
    elif character.islower():
        lower_count+=1
print("Uppercase letters :",upper_count)
print("Lowercase letters :",lower_count)        
