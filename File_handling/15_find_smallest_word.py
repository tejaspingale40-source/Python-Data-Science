with open ("sample.txt","r",encoding="utf-8") as file:
    words=file.read().split()
if words:
    smallest_word=min(words,key=len)
    print("smallest word:",smallest_word)
    print("Length:",len(smallest_word))    
else:
    print("The file does not contain any words.")    