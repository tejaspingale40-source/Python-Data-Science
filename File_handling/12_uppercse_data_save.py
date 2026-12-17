with open ("sample.txt","r",encoding="utf-8") as file:
    data=file.read()
with open ("uppercase.txt","w",encoding="utf-8") as file:
    file.write(data.upper())
print("Upperecase content saved in uppercase.txt",)    
