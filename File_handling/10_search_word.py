with open ("sample.txt","r",encoding="utf-8") as file:
    data=file.read()

search_word=input("Enter the word to search:").strip()

if search_word and search_word.lower() in data.lower():
    print("Word found in the file")
else:
    print("word not found in file")    