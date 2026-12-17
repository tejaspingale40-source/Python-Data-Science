with open ("sample.txt","r",encoding="utf-8") as file:
    data=file.read()
words=data.split()
print("Total words: ",len(words))    