"""
PYTHON BUILT-IN AND USER-DEFINED FUNCTION PROGRAMS: 1 TO 46
==============================================================
46 logically separate programs in ONE Python file.

HOW TO RUN:

1. Run the file.
2. Enter the no of program which you want to run
3. Only the selected program will execute.

Example:
        Enter Program number: 12

Programs 351-20 demonstrate built-in functions.
Programs 21-46 demonstrate user-defined functions and variable scope.
Each program is in its own if/elif block. Functions are defined only
inside the selected program where the topic requires them.
"""

RUN_PROGRAM =int(input("Enter Program number: "))


if RUN_PROGRAM == 1:
    # PROGRAM 1: Length Function
    # Explanation: len() returns the number of elements in a collection.
    values = [10, 20, 30, 40, 50]
    print("List:", values)
    print("Length:", len(values))

elif RUN_PROGRAM == 2:
    # PROGRAM 2: Sum Function
    # Explanation: sum() adds all numeric elements in an iterable.
    numbers = [10, 20, 30, 40]
    print("Numbers:", numbers)
    print("Sum:", sum(numbers))

elif RUN_PROGRAM == 3:
    # PROGRAM 3: Maximum Function
    # Explanation: max() returns the largest item in an iterable.
    numbers = [45, 12, 89, 34, 67]
    print("Numbers:", numbers)
    print("Maximum:", max(numbers))

elif RUN_PROGRAM == 4:
    # PROGRAM 4: Minimum Function
    # Explanation: min() returns the smallest item in an iterable.
    numbers = [45, 12, 89, 34, 67]
    print("Numbers:", numbers)
    print("Minimum:", min(numbers))

elif RUN_PROGRAM == 5:
    # PROGRAM 5: Absolute Function
    # Explanation: abs() returns the non-negative magnitude of a number.
    number = int(input("Enter an integer: "))
    print("Absolute value:", abs(number))

elif RUN_PROGRAM == 6:
    # PROGRAM 6: Round Function
    # Explanation: round() rounds a number to the requested number of decimal places.
    number = float(input("Enter a decimal number: "))
    digits = int(input("How many decimal places? "))
    print("Rounded value:", round(number, digits))

elif RUN_PROGRAM == 7:
    # PROGRAM 7: Any Function
    # Explanation: any() returns True if at least one element is truthy.
    values = [0, False, "", 25, None]
    print("Values:", values)
    print("Does any element evaluate to True?", any(values))

elif RUN_PROGRAM == 8:
    # PROGRAM 8: All Function
    # Explanation: all() returns True only when every element is truthy.
    values = [10, 20, 30, 0]
    print("Values:", values)
    print("Do all elements evaluate to True?", all(values))

elif RUN_PROGRAM == 9:
    # PROGRAM 9: Enumerate Function
    # Explanation: enumerate() supplies an index and value while looping.
    fruits = ["Apple", "Banana", "Mango"]
    for index, fruit in enumerate(fruits, start=1):
        print(index, fruit)

elif RUN_PROGRAM == 10:
    # PROGRAM 10: Zip Function
    # Explanation: zip() combines corresponding elements from iterables; it stops at the shortest iterable.
    names = ["Amit", "Neha", "Ravi"]
    marks = [85, 92, 78]
    for name, score in zip(names, marks):
        print(name, ":", score)

elif RUN_PROGRAM == 11:
    # PROGRAM 11: Map Function
    # Explanation: map() applies a function to every element of an iterable.
    numbers = [1, 2, 3, 4, 5]
    squares = list(map(lambda number: number ** 2, numbers))
    print("Original numbers:", numbers)
    print("Squares using map():", squares)

elif RUN_PROGRAM == 12:
    # PROGRAM 12: Filter Function
    # Explanation: filter() keeps only elements for which the condition returns True.
    numbers = [5, 12, 17, 20, 23, 30]
    even_numbers = list(filter(lambda number: number % 2 == 0, numbers))
    print("Original numbers:", numbers)
    print("Even numbers using filter():", even_numbers)

elif RUN_PROGRAM == 13:
    # PROGRAM 13: Sorted Function With Key
    # Explanation: sorted() returns a new sorted list; key selects the value used for sorting.
    students = [("Amit", 85), ("Neha", 92), ("Ravi", 78)]
    sorted_students = sorted(students, key=lambda student: student[1])
    print("Students sorted by marks:", sorted_students)

elif RUN_PROGRAM == 14:
    # PROGRAM 14: Reversed Function
    # Explanation: reversed() returns an iterator that visits elements in reverse order.
    numbers = [10, 20, 30, 40, 50]
    print("Original list:", numbers)
    print("Reversed list:", list(reversed(numbers)))

elif RUN_PROGRAM == 15:
    # PROGRAM 15: Range Function
    # Explanation: range() generates a sequence of integers; the stop value is excluded.
    print("Numbers from 1 to 10:")
    for number in range(1, 11):
        print(number, end=" ")
    print()
    print("Even numbers from 2 to 10:")
    for number in range(2, 11, 2):
        print(number, end=" ")

elif RUN_PROGRAM == 16:
    # PROGRAM 16: Type Function With Collections
    # Explanation: type() reports the class/type of an object.
    values = [10, 20, 30]
    coordinates = (10, 20)
    unique_values = {10, 20, 30}
    student = {"name": "Amit", "age": 20}
    print("List type:", type(values))
    print("Tuple type:", type(coordinates))
    print("Set type:", type(unique_values))
    print("Dictionary type:", type(student))

elif RUN_PROGRAM == 17:
    # PROGRAM 17: Id Function
    # Explanation: id() returns an object's identity during its lifetime. Assignment makes second_list refer to the same object.
    first_list = [10, 20, 30]
    second_list = first_list
    third_list = [10, 20, 30]
    print("ID of first_list:", id(first_list))
    print("ID of second_list:", id(second_list))
    print("ID of third_list:", id(third_list))
    print("first_list is second_list:", first_list is second_list)
    print("first_list is third_list:", first_list is third_list)

elif RUN_PROGRAM == 18:
    # PROGRAM 18: Sorted Numbers Using Builtins
    # Explanation: sorted() returns a new sorted list and leaves the original list unchanged.
    numbers = [45, 12, 89, 34, 67, 23]
    print("Original numbers:", numbers)
    print("Ascending order:", sorted(numbers))
    print("Descending order:", sorted(numbers, reverse=True))

elif RUN_PROGRAM == 19:
    # PROGRAM 19: Built In Function Combination
    # Explanation: This example combines len(), sum(), max(), and min() to summarize numeric data.
    numbers = [12, 45, 23, 67, 34, 89]
    print("Numbers:", numbers)
    print("Count:", len(numbers))
    print("Total:", sum(numbers))
    print("Average:", sum(numbers) / len(numbers))
    print("Highest:", max(numbers))
    print("Lowest:", min(numbers))

elif RUN_PROGRAM == 20:
    # PROGRAM 20: Built In Function Practice
    # Explanation: Practice combines string methods, split(), len(), sorted(), and any().
    text = input("Enter a sentence: ")
    words = text.split()
    print("Original text:", text)
    print("Uppercase:", text.upper())
    print("Word count:", len(words))
    print("Characters including spaces:", len(text))
    print("Sorted words:", sorted(words))
    print("Does any word have more than 5 characters?", any(len(word) > 5 for word in words))

elif RUN_PROGRAM == 21:
    # PROGRAM 21: Simple User Defined Function
    # Explanation: def defines a function; calling its name runs the function.
    # A function is a reusable block of code defined with def.
    def greet():
        print("Welcome to Python functions!")
    
    greet()  # Calling the function executes its body.

elif RUN_PROGRAM == 22:
    # PROGRAM 22: Function With Parameter
    # Explanation: The name parameter receives the argument supplied in the function call.
    # A parameter receives a value when the function is called.
    def greet(name):
        print("Hello,", name)
    
    greet("Amit")

elif RUN_PROGRAM == 23:
    # PROGRAM 23: Function With Two Parameters
    # Explanation: A function can accept more than one parameter.
    # This function accepts two parameters and displays their sum.
    def add_numbers(first, second):
        print("Sum:", first + second)
    
    add_numbers(15, 25)

elif RUN_PROGRAM == 24:
    # PROGRAM 24: Function With Return
    # Explanation: return passes a computed value back to the caller.
    # return sends a result back to the place where the function was called.
    def square(number):
        return number * number
    
    result = square(6)
    print("Square:", result)

elif RUN_PROGRAM == 25:
    # PROGRAM 25: Function Returning Multiple Values
    # Explanation: Multiple returned values can be unpacked into separate variables.
    # Python can return multiple values as a tuple.
    def calculate(number1, number2):
        total = number1 + number2
        difference = number1 - number2
        product = number1 * number2
        return total, difference, product
    
    addition, subtraction, multiplication = calculate(20, 5)
    print("Sum:", addition)
    print("Difference:", subtraction)
    print("Product:", multiplication)

elif RUN_PROGRAM == 26:
    # PROGRAM 26: Positional Arguments
    # Explanation: The first argument goes to the first parameter, the second to the second, and so on.
    # Positional arguments are matched to parameters by their order.
    def student_details(name, age, city):
        print("Name:", name)
        print("Age:", age)
        print("City:", city)
    
    student_details("Neha", 21, "Solapur")

elif RUN_PROGRAM == 27:
    # PROGRAM 27: Keyword Arguments
    # Explanation: Keyword arguments explicitly associate each value with a parameter name.
    # Keyword arguments identify parameters by name, so order can vary.
    def student_details(name, age, city):
        print("Name:", name)
        print("Age:", age)
        print("City:", city)
    
    student_details(city="Solapur", name="Amit", age=20)

elif RUN_PROGRAM == 28:
    # PROGRAM 28: Default Arguments
    # Explanation: Default arguments make a parameter optional when a suitable default is provided.
    # A default value is used when the caller omits that argument.
    def greet(name, message="Welcome to Python!"):
        print(message, name)
    
    greet("Amit")
    greet("Neha", "Good morning,")

elif RUN_PROGRAM == 29:
    # PROGRAM 29: Variable Length Arguments
    # Explanation: *args allows a function to accept any number of positional arguments.
    # *args collects extra positional arguments into a tuple.
    def calculate_total(*numbers):
        print("Received values:", numbers)
        print("Total:", sum(numbers))
    
    calculate_total(10, 20)
    calculate_total(5, 10, 15, 20)

elif RUN_PROGRAM == 30:
    # PROGRAM 30: Keyword Variable Length Arguments
    # Explanation: **kwargs allows a function to accept any number of named arguments.
    # **kwargs collects extra keyword arguments into a dictionary.
    def display_details(**details):
        for key, value in details.items():
            print(key, ":", value)
    
    display_details(name="Amit", Roll_no=101,age=20, city="Solapur")

elif RUN_PROGRAM == 31:
    # PROGRAM 31: Function With List
    # Explanation: The function receives a list and iterates through its elements.
    # A list can be passed as an argument to a function.
    def display_marks(marks):
        print("Student marks:")
        for mark in marks:
            print(mark)
    
    student_marks = [85, 92, 78, 88]
    display_marks(student_marks)

elif RUN_PROGRAM == 32:
    # PROGRAM 32: Function With Tuple
    # Explanation: The function accepts a tuple and accesses its elements by index.
    # A tuple can be passed to a function and its values can be read.
    def display_coordinates(point):
        print("X coordinate:", point[0])
        print("Y coordinate:", point[1])
    
    location = (12, 25)
    display_coordinates(location)

elif RUN_PROGRAM == 33:
    # PROGRAM 33: Function With Set
    # Explanation: The function receives a set containing only unique values.
    # A set can be passed to a function; its elements are unique and unordered.
    def display_unique_values(values):
        for value in values:
            print(value)
    
    numbers = {10, 20, 30, 20, 10}
    display_unique_values(numbers)

elif RUN_PROGRAM == 34:
    # PROGRAM 34: Function With Dictionary
    # Explanation: The function receives a dictionary and uses items() to access keys and values.
    # A dictionary can be passed to a function and processed as key-value pairs.
    def display_student(student):
        for key, value in student.items():
            print(key, ":", value)
    
    student_record = {"name": "Neha", "age": 21, "city": "Solapur"}
    display_student(student_record)

elif RUN_PROGRAM == 35:
    # PROGRAM 35: Even Odd Function
    # Explanation: A number is even when its remainder after division by 2 is zero.
    # The function checks divisibility by 2 using the remainder operator.
    def check_even_odd(number):
        if number % 2 == 0:
            print(number, "is Even")
        else:
            print(number, "is Odd")
    
    value = int(input("Enter a number: "))
    check_even_odd(value)

elif RUN_PROGRAM == 36:
    # PROGRAM 36: Positive Negative Function
    # Explanation: The function uses if/elif/else to distinguish positive, negative, and zero.
    # Compare the number with zero to identify its sign.
    def check_number(number):
        if number > 0:
            print("Positive number")
        elif number < 0:
            print("Negative number")
        else:
            print("Zero")
    
    value = float(input("Enter a number: "))
    check_number(value)

elif RUN_PROGRAM == 37:
    # PROGRAM 37: Maximum Function User Defined
    # Explanation: The function uses a comparison and return statement to find the larger value.
    # This user-defined function compares two values and returns the larger one.
    def find_maximum(first, second):
        if first > second:
            return first
        return second
    
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Maximum:", find_maximum(a, b))

elif RUN_PROGRAM == 38:
    # PROGRAM 38: Factorial Function
    # Explanation: The function multiplies each integer from 1 through the input number.
    # Factorial of n is the product of all integers from 1 to n.
    # This iterative version also handles 0!, which equals 1.
    def factorial(number):
        result = 1
        for value in range(1, number + 1):
            result *= value
        return result
    
    n = int(input("Enter a non-negative integer: "))
    if n < 0:
        print("Factorial is not defined for negative integers.")
    else:
        print("Factorial:", factorial(n))

elif RUN_PROGRAM == 39:
    # PROGRAM 39: Prime Check Function
    # Explanation: The function tests possible divisors up to the square root of the number.
    # A prime number is greater than 1 and has exactly two positive factors.
    def is_prime(number):
        if number < 2:
            return False
        for divisor in range(2, int(number ** 0.5) + 1):
            if number % divisor == 0:
                return False
        return True
    
    n = int(input("Enter an integer: "))
    if is_prime(n):
        print(n, "is a prime number.")
    else:
        print(n, "is not a prime number.")

elif RUN_PROGRAM == 40:
    # PROGRAM 40: Fibonacci Function
    # Explanation: The function repeatedly updates the previous two terms to generate the sequence.
    # Fibonacci sequence starts with 0 and 1; each next term is their sum.
    def fibonacci(count):
        first, second = 0, 1
        sequence = []
        for _ in range(count):
            sequence.append(first)
            first, second = second, first + second
        return sequence
    
    terms = int(input("How many terms do you want? "))
    if terms < 0:
        print("Enter a non-negative number of terms.")
    else:
        print("Fibonacci sequence:", fibonacci(terms))

elif RUN_PROGRAM == 41:
    # PROGRAM 41: Local Variable
    # Explanation: A local variable exists within the function where it is assigned.
    # A variable created inside a function is local to that function.
    def show_number():
        number = 100
        print("Inside function:", number)
    
    show_number()
    # The local variable number is not available outside the function.

elif RUN_PROGRAM == 42:
    # PROGRAM 42: Global Variable
    # Explanation: A function can read a global variable when it is not shadowed by a local variable.
    # A global variable is created outside a function.
    message = "Hello from the global scope"
    
    def display_message():
        print(message)  # The function can read the global variable.
    
    display_message()
    print("Outside function:", message)

elif RUN_PROGRAM == 43:
    # PROGRAM 43: Local And Global Variables
    # Explanation: The local variable shadows the global variable only inside the function.
    # A local variable can have the same name as a global variable.
    value = 50  # Global variable
    
    def show_values():
        value = 20  # Local variable; it does not change the global value.
        print("Local value:", value)
    
    show_values()
    print("Global value:", value)

elif RUN_PROGRAM == 44:
    # PROGRAM 44: Global Keyword
    # Explanation: global tells Python that assignment should update the module-level variable.
    # The global keyword allows a function to reassign a global variable.
    counter = 10
    
    def increase_counter():
        global counter
        counter = counter + 1
    
    print("Before function call:", counter)
    increase_counter()
    print("After function call:", counter)

elif RUN_PROGRAM == 45:
    # PROGRAM 45: Variable Scope Function
    # Explanation: Global names can be read inside the function; local names are limited to the function.
    # This example shows local and global scope in one program.
    course = "Python"  # Global scope
    
    def show_course():
        topic = "Functions"  # Local scope
        print("Course:", course)
        print("Topic:", topic)
    
    show_course()
    print("Global course outside function:", course)
    # topic cannot be accessed here because it is local to show_course().

elif RUN_PROGRAM == 46:
    # PROGRAM 46: Function Calculator
    # Explanation: This calculator uses separate user-defined functions for arithmetic operations and checks division by zero.
    # Each operation is defined as a separate function.
    def add(a, b):
        return a + b
    
    def subtract(a, b):
        return a - b
    
    def multiply(a, b):
        return a * b
    
    def divide(a, b):
        if b == 0:
            return "Cannot divide by zero"
        return a / b
    
    first = float(input("Enter first number: "))
    second = float(input("Enter second number: "))
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    choice = input("Choose an operation (1-4): ")
    
    if choice == "1":
        print("Result:", add(first, second))
    elif choice == "2":
        print("Result:", subtract(first, second))
    elif choice == "3":
        print("Result:", multiply(first, second))
    elif choice == "4":
        print("Result:", divide(first, second))
    else:
        print("Invalid operation selected.")

else:
    print("Invalid program number. Choose a number from 1 to 46.")
