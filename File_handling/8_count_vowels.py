with open ("sample.txt","r",encoding="utf-8") as file:
    data=file.read().lower()

count=0
for character in data:
    if character in "aeiou":
        count+=1
print("Total vowels :",count)        