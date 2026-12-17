def fun11(a):
    def fun12():
        a()
    return fun12 

@fun11
def hi():
    print("hello humans")
hi()       


def sudip(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper

@sudip
def greet():
    print("Hello , World")
greet()        