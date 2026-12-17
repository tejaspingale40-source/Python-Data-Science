with open ("sample.txt","r",encoding="utf-8") as file:
    words=file.read().split()
if words:
    longest_word=max(words,key=len)
    print("Longest word:",longest_word)
    print("Length:",len(longest_word))    
else:
    print("The file does not contain any words.")    