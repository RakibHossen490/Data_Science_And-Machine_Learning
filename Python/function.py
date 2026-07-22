# A function is a block of code which only runs when it is called.You can pass data, knows as parameter , into a function. Function  can return data as a result. In pyhton a function is defined using the def keyword

def greet_user():
    print("Hellow, User!")
    
greet_user()

def aoa():
    print("Assalamualaikum, All the way from london")
aoa()

def Name(name): # Add Parameter
    print(f"Assalalamualaikum,{name}")
Name("Rakib")
Name("Raihan")
Name("Foysal")
# Default Parameter
def classes(Class="No Class Submitted"): # Enter Something default at the end of parameter it's called default parameter
    print(f"Your Class is , {Class}, Go to your Class Room")
classes("Class 9")

def squire(number):
    return number*number
print(squire(5))
print(squire(7))

def factorial(n):
    if n==1:
        return 1
    else:
        return n*factorial(n-1)
    
print(factorial(6))