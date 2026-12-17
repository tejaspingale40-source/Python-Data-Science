"""PYTHON DICTIONARY PROGRAMS: 1 TO 36
36 separate programs in one file. No user-defined functions.

HOW TO RUN:

1. Run the file.
2. Enter the no of program which you want to run
3. Only the selected program will execute.

Example:
        Enter Program number: 12
"""

RUN_PROGRAM =int(input("Enter Program number: "))

if RUN_PROGRAM == 1:
    # PROGRAM 1: Dictionary Creation
    # Explanation: A dictionary stores data as key-value pairs. Keys are unique.
    student = {"name": "Amit", "age": 20, "course": "Python"}
    print("Created dictionary:", student)

elif RUN_PROGRAM ==2:
    # PROGRAM 2: Dictionary From User Input
    # Explanation: Collect key-value pairs from the user and store them in a dictionary.
    student = {}
    count = int(input("How many details do you want to enter? "))
    for i in range(count):
        key = input(f"Enter key {i + 1}: ")
        value = input(f"Enter value for {key}: ")
        student[key] = value
    print("Created dictionary:", student)

elif RUN_PROGRAM == 3:
    # PROGRAM 3: Dictionary Access Value
    # Explanation: Square brackets access a value using its key.
    student = {"name": "Amit", "age": 20, "course": "Python"}
    print("Student name:", student["name"])
    print("Student age:", student["age"])

elif RUN_PROGRAM == 4:
    # PROGRAM 4: Dictionary Get Method
    # Explanation: get() returns a value; its optional second argument is used when the key is absent.
    student = {"name": "Amit", "age": 20}
    print("Name:", student.get("name"))
    print("City:", student.get("city", "Key not found"))

elif RUN_PROGRAM == 5:
    # PROGRAM 5: Dictionary Add Item
    # Explanation: Assigning a value to a new key adds a key-value pair.
    student = {"name": "Amit", "age": 20}
    student["city"] = "Solapur"
    print("Dictionary after adding an item:", student)

elif RUN_PROGRAM == 6:
    # PROGRAM 6: Dictionary Update Item
    # Explanation: Assigning a new value to an existing key updates that item.
    student = {"name": "Amit", "age": 20}
    student["age"] = 21
    print("Updated dictionary:", student)

elif RUN_PROGRAM == 7:
    # PROGRAM 7: Dictionary Update Method
    # Explanation: update() changes existing values and adds new key-value pairs.
    student = {"name": "Amit", "age": 20}
    student.update({"age": 21, "city": "Solapur"})
    print("Dictionary after update():", student)

elif RUN_PROGRAM == 8:
    # PROGRAM 8: Dictionary Delete Item
    # Explanation: del removes the specified key-value pair.
    student = {"name": "Amit", "age": 20, "city": "Solapur"}
    del student["age"]
    print("Dictionary after deleting age:", student)

elif RUN_PROGRAM == 9:
    # PROGRAM 9: Dictionary Pop
    # Explanation: pop(key) removes the key and returns its value.
    student = {"name": "Amit", "age": 20, "city": "Solapur"}
    removed_value = student.pop("age")
    print("Removed value:", removed_value)
    print("Remaining dictionary:", student)

elif RUN_PROGRAM == 10:
    # PROGRAM 10: Dictionary Popitem
    # Explanation: popitem() removes and returns the last inserted key-value pair.
    student = {"name": "Amit", "age": 20, "city": "Solapur"}
    removed_item = student.popitem()
    print("Removed item:", removed_item)
    print("Remaining dictionary:", student)

elif RUN_PROGRAM == 11:
    # PROGRAM 11: Dictionary Clear
    # Explanation: clear() removes all items but leaves an empty dictionary.
    student = {"name": "Amit", "age": 20}
    student.clear()
    print("Dictionary after clear():", student)

elif RUN_PROGRAM == 12:
    # PROGRAM 12: Dictionary Keys
    # Explanation: keys() returns a view of all dictionary keys.
    student = {"name": "Amit", "age": 20, "city": "Solapur"}
    print("Dictionary keys:", student.keys())
    print("Keys as a list:", list(student.keys()))

elif RUN_PROGRAM == 13:
    # PROGRAM 13: Dictionary Values
    # Explanation: values() returns a view of all dictionary values.
    student = {"name": "Amit", "age": 20, "city": "Solapur"}
    print("Dictionary values:", student.values())
    print("Values as a list:", list(student.values()))

elif RUN_PROGRAM == 14:
    # PROGRAM 14: Dictionary Items
    # Explanation: items() returns key-value pairs as tuples.
    student = {"name": "Amit", "age": 20, "city": "Solapur"}
    print("Dictionary items:", student.items())
    print("Items as a list:", list(student.items()))

elif RUN_PROGRAM == 15:
    # PROGRAM 15: Dictionary Length
    # Explanation: len() counts the key-value pairs in a dictionary.
    student = {"name": "Amit", "age": 20, "city": "Solapur"}
    print("Number of items:", len(student))

elif RUN_PROGRAM == 16:
    # PROGRAM 16: Dictionary Membership
    # Explanation: The in operator checks whether a key exists in a dictionary.
    student = {"name": "Amit", "age": 20, "city": "Solapur"}
    search_key = input("Enter a key to search: ")
    if search_key in student:
        print("Key exists. Value:", student[search_key])
    else:
        print("Key does not exist.")

elif RUN_PROGRAM == 17:
    # PROGRAM 17: Iterate Dictionary Keys
    # Explanation: A for loop over a dictionary visits its keys by default.
    student = {"name": "Amit", "age": 20, "city": "Solapur"}
    for key in student:
        print(key)

elif RUN_PROGRAM == 18:
    # PROGRAM 18: Iterate Dictionary Values
    # Explanation: values() lets the loop visit each dictionary value.
    student = {"name": "Amit", "age": 20, "city": "Solapur"}
    for value in student.values():
        print(value)

elif RUN_PROGRAM == 19:
    # PROGRAM 19: Iterate Dictionary Items
    # Explanation: items() provides each key and value together for unpacking.
    student = {"name": "Amit", "age": 20, "city": "Solapur"}
    for key, value in student.items():
        print(key, ":", value)

elif RUN_PROGRAM == 20:
    # PROGRAM 20: Dictionary Copy
    # Explanation: copy() creates a separate shallow copy of the dictionary.
    original = {"name": "Amit", "age": 20}
    copied = original.copy()
    copied["age"] = 21
    print("Original dictionary:", original)
    print("Copied dictionary:", copied)

elif RUN_PROGRAM == 21:
    # PROGRAM 21: Dictionary From Lists
    # Explanation: zip() pairs corresponding list elements; dict() creates the dictionary.
    keys = ["name", "age", "city"]
    values = ["Amit", 20, "Solapur"]
    student = dict(zip(keys, values))
    print("Created dictionary:", student)

elif RUN_PROGRAM == 22:
    # PROGRAM 22: Dictionary Fromkeys
    # Explanation: fromkeys() creates keys with one common initial value.
    subjects = ["English", "Maths", "Science"]
    subject_status = dict.fromkeys(subjects, "Not Started")
    print("Subject dictionary:", subject_status)

elif RUN_PROGRAM == 23:
    # PROGRAM 23: Nested Dictionary
    # Explanation: A nested dictionary stores dictionaries as values inside an outer dictionary.
    students = {
        "student1": {"name": "Amit", "marks": 85},
        "student2": {"name": "Neha", "marks": 92}
    }
    print("All student records:", students)
    print("Student 1 name:", students["student1"]["name"])
    print("Student 2 marks:", students["student2"]["marks"])

elif RUN_PROGRAM == 24:
    # PROGRAM 24: Dictionary Of Student Marks
    # Explanation: Student names are keys and their marks are values.
    marks = {"Amit": 85, "Neha": 92, "Ravi": 78, "Sara": 88}
    for name, score in marks.items():
        print(name, "scored", score, "marks")

elif RUN_PROGRAM == 25:
    # PROGRAM 25: Dictionary Maximum Value
    # Explanation: max() with key=marks.get finds the key having the highest value.
    marks = {"Amit": 85, "Neha": 92, "Ravi": 78, "Sara": 88}
    topper = max(marks,key=marks.get)
    print("Student with highest marks:", topper)
    print("Highest marks:", marks[topper])

elif RUN_PROGRAM == 26:
    # PROGRAM 26: Dictionary Minimum Value
    # Explanation: min() with key=marks.get finds the key having the lowest value.
    marks = {"Amit": 85, "Neha": 92, "Ravi": 78, "Sara": 88}
    lowest = min(marks, key=marks.get)
    print("Student with lowest marks:", lowest)
    print("Lowest marks:", marks[lowest])

elif RUN_PROGRAM == 27:
    # PROGRAM 27: Word Frequency Dictionary
    # Explanation: split() separates words; get(word, 0) helps count each occurrence.
    sentence = input("Enter a sentence: ").lower()
    word_frequency = {}
    for word in sentence.split():
        word_frequency[word] = word_frequency.get(word, 0) + 1
    print("Word frequency:", word_frequency)

elif RUN_PROGRAM == 28:
    # PROGRAM 28: Character Frequency Dictionary
    # Explanation: Each character is a key; its value stores how many times it occurs. Spaces are skipped.
    text = input("Enter a string: ")
    character_frequency = {}
    for character in text:
        if character != " ":
            character_frequency[character] = character_frequency.get(character, 0) + 1
    print("Character frequency:", character_frequency)

elif RUN_PROGRAM == 29:
    # PROGRAM 29: Merge Two Dictionaries
    # Explanation: The | operator merges dictionaries in Python 3.9 and later. The right side wins on duplicate keys.
    first = {"name": "Amit", "age": 20}
    second = {"city": "Solapur", "course": "Python"}
    merged = first | second
    print("First dictionary:", first)
    print("Second dictionary:", second)
    print("Merged dictionary:", merged)

elif RUN_PROGRAM == 30:
    # PROGRAM 30: Dictionary Comprehension
    # Explanation: Dictionary comprehension creates a dictionary from an expression and an iterable.
    squares = {number: number ** 2 for number in range(1, 6)}
    print("Number and square dictionary:", squares)

elif RUN_PROGRAM == 31:
    # PROGRAM 31: Dictionary Comprehension With Condition
    # Explanation: The if condition includes only even numbers in the new dictionary.
    even_squares = {number: number ** 2 for number in range(1, 11) if number % 2 == 0}
    print("Even number squares:", even_squares)

elif RUN_PROGRAM == 32:
    # PROGRAM 32: Sort Dictionary By Key
    # Explanation: sorted() arranges keys alphabetically; a comprehension builds a new dictionary.
    prices = {"Banana": 40, "Apple": 120, "Mango": 80}
    sorted_by_key = {key: prices[key] for key in sorted(prices)}
    print("Original dictionary:", prices)
    print("Sorted by key:", sorted_by_key)

elif RUN_PROGRAM == 33:
    # PROGRAM 33: Sort Dictionary By Value
    # Explanation: sorted() orders the key-value pairs by item[1], which is the value.
    prices = {"Banana": 40, "Apple": 120, "Mango": 80}
    sorted_by_value = dict(sorted(prices.items(), key=lambda item: item[1]))
    print("Original dictionary:", prices)
    print("Sorted by value:", sorted_by_value)

elif RUN_PROGRAM == 34:
    # PROGRAM 34: Find Key By Value
    # Explanation: Search the dictionary items and collect keys whose values match the entered marks.
    student_marks = {"Amit": 85, "Neha": 92, "Ravi": 78}
    search_marks = int(input("Enter marks to find the student: "))
    matching_names = [name for name, marks in student_marks.items() if marks == search_marks]
    if matching_names:
        print("Student(s) with", search_marks, "marks:", matching_names)
    else:
        print("No student found with those marks.")

elif RUN_PROGRAM == 35:
    # PROGRAM 35: Invert Dictionary
    # Explanation: A comprehension swaps keys and values. Original values should be unique and hashable.
    original = {"Amit": 85, "Neha": 92, "Ravi": 78}
    inverted = {value: key for key, value in original.items()}
    print("Original dictionary:", original)
    print("Inverted dictionary:", inverted)

elif RUN_PROGRAM == 36:
    # PROGRAM 36: Remove Duplicate Values Dictionary
    # Explanation: Keep the first key for each value; a set tracks values already seen.
    original = {"a": 10, "b": 20, "c": 10, "d": 30, "e": 20}
    unique_values = {}
    seen_values = set()
    for key, value in original.items():
        if value not in seen_values:
            unique_values[key] = value
            seen_values.add(value)
    print("Original dictionary:", original)
    print("Dictionary after removing duplicate values:", unique_values)

else:
    print("Invalid program number. Choose a number from 1 to 36.")
