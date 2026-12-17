with open ("sample.txt","r",encoding="utf-8") as file:
    words=file.read().lower().split()

search_word=input("Enter the word whose frequency you want : ").lower().split()
print("Word frequency :", words.count(search_word))