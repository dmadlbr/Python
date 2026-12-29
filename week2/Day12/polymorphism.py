# method overriding
class Animal():
    def sound(self):
        print('Animal makes sound')
class Cat():
    def sound(self):
        print('Cat meows')

c = Cat()
c.sound()

# operator overloading
class Book():
    def __init__(self, pages):
        self.pages = pages
    def __add__(self, other):
        return self.pages + other.pages
    
book1 = Book(400)
book2 = Book(250)
      
result = book1 + book2
print(result)  

class Book():
    def __init__(self, pages):
        self.pages = pages
    def __sub__(self,other):
        return self.pages - other.pages
    
book3 = Book(222)
book4 = Book(111)
print(book3 - book4)

# Method overloading
    # a)Using Default Arguments
class Calculator():
    def add(self, a, b, c = 0):
        return a + b + c
obj = Calculator()
obj1 = obj.add(1,2)
obj2 = obj.add(1,2,3)

print(obj1)
print(obj2)

    # b) Using *args (arbitrary arguments)
class Calculator():
    def largest(self, *args):
        return max(*args)
num1 = Calculator()
print(num1.largest(1,5,7,8,0,5))      
