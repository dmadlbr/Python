def greet():
    print('Welcome to Python Programming')
greet()
# print(greet()) --> Welcome to Python Programming
#                    none

def greet():
    return 'Welcome to Python Programming'
print(greet())
# returning value will go to wherever function is called. here,
                                                            # print('Welcome to Python Programming') because we called greet inside print

def addition():
    a = 11
    b = 22
    return a + b
print(addition())

def subtraction(a, b):
    return a - b
print(subtraction(5,3))

# Arguments
# 1) Positional Arguments
def multiplication(a, b):
    return a * b
print(subtraction(5,3))

# 2) Keyword Arguments
def Info(name, age):
    print(f"My name is {name}")
    print(f"Iam {age} years old")
Info(age=20,name='Mathew')

# 3) Default Arguments
def info(name = 'Guest'):
    print(f'Hello {name}' )
info()
info('Ruby')

def details(age,name='Guest'):
    print(f' Hello {name}  age:{age}' )
details(55,'bee')

# 4. Arbitrary Positional Arguments --> returns Tuple
def numbers(*args):
    print(args)
numbers(1,2,3,4,5)

def numbers2(a, *args):
    print(a)
    print(args)
numbers2(1,2,3,4,5)

# 5. Arbitrary Keyword Arguments --> returns Dictionary
def stu_details(**kwargs):
    print(kwargs)
    print(len(kwargs))
    print(kwargs['name'])
    
stu_details(
    name = 'arun',
    age = 20,
    course = 'python'
)

# Eg:
def addition(a, b):
    return a + b
total = addition(5,4)
print(total)
double = total * 2
print(double)

# Returning Multiple Values
def calculation(a,b):
    addition = a + b
    subtraction = a - b
    multiplication = a * b
    division = a / b
    return addition, subtraction, multiplication, division

print(calculation(8 , 5)) #OR
result = calculation(8, 5)
print(result)

a, b, c, d = calculation(8,5)
print(a)
print(b)
print(c)
print(d)

print(a,b,c,d)

# 6. Lambda Function
square = lambda x : x * x
print(square(5))

sub = lambda x , b : x - b
print(sub(10, 8))

# 7. Generator Function
def gen_fun():
    yield 10000
    yield 555 + 1
    yield 6
result = gen_fun()
print(next(result))
print(next(result))
print(next(result))
# print(next(result)) --> StopIteration

# OR
def gen_function():
    for i in range(1,6):
        yield i
        
for number in gen_function():
    print(number)
    
# def gen_function():
#     for i in range(1,6):
#         yield i
        
#     print(i)
print('---------')
# Iterators - An iterator is an object that allows you to access elements one at a time using the next() function. It uses iter() to create an iterator and next() to retrieve the next element
numbers = [1,2,3,4,5,6,7,8,9,10]
my_iterator = iter(numbers)
print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))

# 8. Decarotor functions
def decorate_fun(fun):
    def wrapper():
        print('before')
        fun()
        print('after')
    return wrapper

@decorate_fun
def greet():
    print('greetings')
greet()

def display():
    print('displayed')
display()

@decorate_fun
def display2():
    print('displayed')
display2()

# map(function,iterable)
numbers = [1,2,3,4,5,6]
result = tuple(map(lambda x: x**2,numbers ))
print(result)

# filter
result2 = list(filter(lambda x: x>3,numbers))
print(result2)