"""
PYTHON SET PROGRAMS: 1 TO 33
================================
33 logically separate beginner-level programs in ONE Python file.

HOW TO RUN:

1. Run the file.
2. Enter the no of program which you want to run
3. Only the selected program will execute.

Example:
        Enter Program number: 12
    

No user-defined functions are used. Each program is written directly
inside its own if/elif section, with explanatory comments.
"""


RUN_PROGRAM =int(input("Enter Program number: "))


if RUN_PROGRAM == 1:
    # PROGRAM 1: Set Creation
    # A set stores unique elements; duplicate values are removed automatically.
    numbers = {10, 20, 30, 40, 20}
    print("Created set:", numbers)

elif RUN_PROGRAM == 2:
    # PROGRAM 2: Set From List
    # set() converts a list into a set and removes duplicate values.
    numbers = [10, 20, 30, 20, 40, 10]
    number_set = set(numbers)
    print("Original list:", numbers)
    print("Set created from list:", number_set)

elif RUN_PROGRAM == 3:
    # PROGRAM 3: Set From User Input
    # split() separates the entered values; map(int, ...) converts them to integers.
    values = input("Enter numbers separated by spaces: ").split()
    number_set = set(map(int, values))
    print("Set:", number_set)

elif RUN_PROGRAM == 4:
    # PROGRAM 4: Empty Set
    # Use set() to create an empty set. {} creates an empty dictionary.
    empty_set = set()
    print("Empty set:", empty_set)
    print("Data type:", type(empty_set))

elif RUN_PROGRAM == 5:
    # PROGRAM 5: Set Add
    # add() inserts one element into a set.
    fruits = {"apple", "banana"}
    print("Before add:", fruits)
    fruits.add("mango")
    print("After add:", fruits)

elif RUN_PROGRAM == 6:
    # PROGRAM 6: Set Update
    # update() inserts multiple elements from an iterable into a set.
    numbers = {10, 20, 30}
    numbers.update([30, 40, 50])
    print("Set after update:", numbers)

elif RUN_PROGRAM == 7:
    # PROGRAM 7: Set Remove
    # remove() deletes an element; it raises KeyError if the element is absent.
    numbers = {10, 20, 30, 40}
    value = int(input("Enter a number to remove: "))
    if value in numbers:
        numbers.remove(value)
        print("Updated set:", numbers)
    else:
        print(value, "is not present in the set.")

elif RUN_PROGRAM == 8:
    # PROGRAM 8: Set Discard
    # discard() removes an element if present and does not raise an error if absent.
    numbers = {10, 20, 30, 40}
    value = int(input("Enter a number to discard: "))
    numbers.discard(value)
    print("Updated set:", numbers)

elif RUN_PROGRAM == 9:
    # PROGRAM 9: Set Pop
    # pop() removes and returns an arbitrary element because sets are unordered.
    numbers = {10, 20, 30, 40}
    if numbers:
        removed = numbers.pop()
        print("Removed element:", removed)
        print("Remaining set:", numbers)
    else:
        print("The set is empty.")

elif RUN_PROGRAM == 10:
    # PROGRAM 10: Set Clear
    # clear() removes all elements but keeps the variable as an empty set.
    numbers = {10, 20, 30}
    numbers.clear()
    print("Set after clear():", numbers)

elif RUN_PROGRAM == 11:
    # PROGRAM 11: Set Length
    # len() returns the number of unique elements in a set.
    numbers = {10, 20, 20, 30, 40}
    print("Set:", numbers)
    print("Number of elements:", len(numbers))

elif RUN_PROGRAM == 12:
    # PROGRAM 12: Set Membership
    # The in operator checks whether an element exists in a set.
    numbers = {10, 20, 30, 40}
    value = int(input("Enter a number to search: "))
    if value in numbers:
        print(value, "is present in the set.")
    else:
        print(value, "is not present in the set.")

elif RUN_PROGRAM == 13:
    # PROGRAM 13: Set Union
    # The | operator combines elements from both sets without duplicates.
    first = {1, 2, 3}
    second = {3, 4, 5}
    print("Union:", first | second)

elif RUN_PROGRAM == 14:
    # PROGRAM 14: Set Intersection
    # The & operator returns only elements common to both sets.
    first = {1, 2, 3, 4}
    second = {3, 4, 5, 6}
    print("Intersection:", first & second)

elif RUN_PROGRAM == 15:
    # PROGRAM 15: Set Difference
    # The - operator returns elements in the first set but not in the second.
    first = {1, 2, 3, 4}
    second = {3, 4, 5}
    print("First - second:", first - second)
    print("Second - first:", second - first)

elif RUN_PROGRAM == 16:
    # PROGRAM  16: Set Symmetric Difference
    # The ^ operator returns elements in either set, but not in both.
    first = {1, 2, 3, 4}
    second = {3, 4, 5, 6}
    print("Symmetric difference:", first ^ second)

elif RUN_PROGRAM == 17:
    # PROGRAM 17: Set Union Method
    # union() returns a new set containing all unique elements from both sets.
    first = {10, 20, 30}
    second = {30, 40, 50}
    result = first.union(second)
    print("Union using union():", result)

elif RUN_PROGRAM == 18:
    # PROGRAM 18: Set Intersection Method
    # intersection() returns a new set containing common elements.
    first = {10, 20, 30, 40}
    second = {30, 40, 50}
    result = first.intersection(second)
    print("Intersection using intersection():", result)

elif RUN_PROGRAM == 19:
    # PROGRAM 19: Set Difference Method
    # difference() returns elements present in the calling set only.
    first = {10, 20, 30, 40}
    second = {30, 40, 50}
    print("first.difference(second):", first.difference(second))
    print("second.difference(first):", second.difference(first))

elif RUN_PROGRAM == 20:
    # PROGRAM 20: Set Symmetric Difference Method
    # symmetric_difference() returns elements that belong to exactly one set.
    first = {10, 20, 30}
    second = {30, 40, 50}
    print("Symmetric difference:", first.symmetric_difference(second))

elif RUN_PROGRAM == 21:
    # PROGRAM 21: Subset Check
    # A is a subset of B if every element of A is also present in B.
    first = {1, 2}
    second = {1, 2, 3, 4}
    print("Is first a subset of second?", first.issubset(second))

elif RUN_PROGRAM == 22:
    # PROGRAM 22: Superset Check
    # A is a superset of B if A contains every element of B.
    first = {1, 2, 3, 4}
    second = {1, 2}
    print("Is first a superset of second?", first.issuperset(second))

elif RUN_PROGRAM == 23:
    # PROGRAM 23: Disjoint Set Check
    # Two sets are disjoint when they have no common elements.
    first = {1, 2, 3}
    second = {4, 5, 6}
    print("Are the sets disjoint?", first.isdisjoint(second))

elif RUN_PROGRAM == 24:
    # PROGRAM 24: Set To List
    # list() converts a set into a list. Set element order is not guaranteed.
    values = {"red", "green", "blue"}
    value_list = list(values)
    print("Original set:", values)
    print("Converted list:", value_list)

elif RUN_PROGRAM == 25:
    # PROGRAM 25: List To Set
    # set() converts a list into a set and removes duplicate values.
    values = [5, 10, 5, 15, 10, 20]
    value_set = set(values)
    print("Original list:", values)
    print("Converted set:", value_set)

elif RUN_PROGRAM == 26:
    # PROGRAM 26: Remove Duplicates Using Set
    # Converting a list to a set removes duplicates.
    # Converting it back to a list gives unique values; order is not guaranteed.
    values = [10, 20, 10, 30, 20, 40, 30]
    unique_values = list(set(values))
    print("Original list:", values)
    print("List after removing duplicates:", unique_values)

elif RUN_PROGRAM == 27:
    # PROGRAM 27: Common Elements Using Set
    # Set intersection finds values that occur in both lists.
    first = [10, 20, 30, 40]
    second = [30, 40, 50, 60]
    common = set(first) & set(second)
    print("First list:", first)
    print("Second list:", second)
    print("Common elements:", common)

elif RUN_PROGRAM == 28:
    # PROGRAM 28: Unique Elements From Two Lists
    # Symmetric difference gives values that occur in one list but not in both.
    first = [1, 2, 3, 4]
    second = [3, 4, 5, 6]
    unique = set(first) ^ set(second)
    print("Unique elements from the two lists:", unique)

elif RUN_PROGRAM == 29:
    # PROGRAM 29: Unique Characters In String
    # set(string) creates a set containing distinct characters.
    text = input("Enter a string: ")
    characters = set(text)
    print("Unique characters:", characters)
    print("Number of unique characters:", len(characters))

elif RUN_PROGRAM == 30:
    # PROGRAM 30: Vowels Using Set
    # Set intersection identifies vowels present in the entered text.
    text = input("Enter a word or sentence: ").lower()
    vowels = {"a", "e", "i", "o", "u"}
    found_vowels = set(text) & vowels
    print("Vowels found:", found_vowels)

elif RUN_PROGRAM == 31:
    # PROGRAM 31: Set Iteration
    # A for loop visits each element. The order is not guaranteed.
    fruits = {"apple", "banana", "mango", "orange"}
    print("Elements in the set:")
    for fruit in fruits:
        print(fruit)

elif RUN_PROGRAM == 32:
    # PROGRAM 32: Set Cardinality
    # Cardinality means the number of elements in a set; use len().
    values = {2, 4, 6, 8, 4, 2}
    print("Set:", values)
    print("Cardinality:", len(values))

elif RUN_PROGRAM == 33:
    # PROGRAM 33: Set Equality
    # == checks whether two sets contain exactly the same elements.
    # Set equality does not depend on the order in which elements are written.
    first = {1, 2, 3}
    second = {3, 2, 1}
    third = {1, 2, 4}
    print("First set:", first)
    print("Second set:", second)
    print("Third set:", third)
    print("First == second:", first == second)
    print("First == third:", first == third)

else:
    print("Invalid program number. Set RUN_PROGRAM to a number from 1 to 33.")
