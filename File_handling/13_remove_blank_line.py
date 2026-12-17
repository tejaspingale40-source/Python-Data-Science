with open ("sample.txt","r",encoding="utf-8") as file:
    lines=file.readlines()
with open ("output.txt","w",encoding="utf-8") as file:
    for line in lines:
        if line.strip():
            file.write(line)
print("Non-blank lines saved i output.txt")               