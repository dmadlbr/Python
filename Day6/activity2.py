# 1.
def greet():
    print("Welcome! Have a great day.")

greet()

# 2.
def student_details():
    print("Name: Anu")
    print("Age: 22")
    print("Course: Python")

student_details()

# 3.
def addition(a, b):
    print("Sum:", a + b)

addition(10, 20)

# 4.
def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    return a / b

print("Addition:", addition(10, 5))
print("Subtraction:", subtraction(10, 5))
print("Multiplication:", multiplication(10, 5))
print("Division:", division(10, 5))

# 5.
def rectangle_area(length, width):
    return length * width

print("Area:", rectangle_area(10, 5))

# 6.
def student(name, course="Python"):
    print("Name:", name)
    print("Course:", course)

student("Anu")
student("Rahul", "Django")

# 7.
def employee(name, age, salary):
    print("Name:", name)
    print("Age:", age)
    print("Salary:", salary)

employee(salary=25000, name="Anu", age=22)

# 8.
def calculate_total(*numbers):
    return sum(numbers)

total = calculate_total(10, 20, 30, 40, 50)
print("Total:", total)

# 9.

# 10.
def calculate(a, b):
    return a + b, a - b, a * b, a / b

add, sub, mul, div = calculate(10, 5)

print("Addition:", add)
print("Subtraction:", sub)
print("Multiplication:", mul)
print("Division:", div)

# 11.
def process_name(name):
    upper = name.upper()
    lower = name.lower()
    length = len(name)
    reverse = name[::-1]

    return upper, lower, length, reverse

upper, lower, length, reverse = process_name("Python")

print("Uppercase:", upper)
print("Lowercase:", lower)
print("Length:", length)
print("Reversed:", reverse)

# 12.
square = lambda x: x * x
cube = lambda x: x * x * x
addition = lambda a, b: a + b
multiplication = lambda a, b: a * b

print("Square:", square(5))
print("Cube:", cube(3))
print("Addition:", addition(10, 20))
print("Multiplication:", multiplication(10, 5))

# 14.
def addition(a, b):
    return a + b

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

result = addition(num1, num2)

print("Sum:", result)

# 14.
def student_marks(python, django, react):
    total = python + django + react
    average = total / 3

    return total, average

total, average = student_marks(80, 90, 85)

print("Total Marks:", total)
print("Average Marks:", average)