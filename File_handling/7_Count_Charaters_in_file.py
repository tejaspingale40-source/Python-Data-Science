with open ("sample.txt","r",encoding="utf-8") as file:
    data=file.read()
print("Total characters(including sapaces and new line):",len(data))    