# 1.Single Inheritance - single parent and child classes
class Parent:
    def speak(self):
        print("Parent can speak")
class Child(Parent):
    pass

c1 = Child()    
c1.speak()

# 
class Parent:
    def speak(self):
        print("Parent can speak")
class Child(Parent):
    def play(self):
        print('Child can play')
        

c1 = Child()    
c1.speak()
c1.play()


# 2. Multiple Inheritance - multiple parent and 1 child
class Father:
    def play(self):
        print('Father can play')
class Mother:
    def sing(self):
        print('Mother can sing')
class Child(Father, Mother):
    pass

c2 = Child()
c2.play()
c2.sing()      

# 3. Multilevel Inheritance-parent inherits from grandparent then child inherits from the parent
class Grandparent:
    def drive(self):
        print('Grandparent can drive')
class Parent(Grandparent):
    def car(self):
        print('Parent has a car')
class Child(Parent):
    pass
    
obj = Child()
obj.car()
obj.drive()

# 4. Hierarchical Inheritance-single parent multiple child
class Animal:
    def sound(self):
        print('Animal makes sound')
class Dog(Animal):
    def bark(self):
        print('Dog barks')
class Cat(Animal):
    def meows(self):
        print('Cat meows')
        
a1 = Dog()
a2 = Cat()

a1.sound()
a1.bark()

a2.sound()
a2.meows()

# 5. Hybrid Inheritance - combination of two or more types of inheritance.
class A:
    def display_a(self):
        print('Hi...Iam A')
class B(A):
    def display_b(self):
        print('Hi...Iam B')
class C(A):
    def display_c(self):
        print('HI...Iam C')
class D(B,C):
    def display_d(self):
        print('Hi...Iam D')
    
obj = D()

obj.display_a()
obj.display_b()
obj.display_c()
obj.display_d()



# super() - built-in Python function used in inheritance to access methods from the parent class
class Parent:
    def house(self):
        print('Parent owns a house')
class Child(Parent):
    def bike(self):
        super().house()
        print('Child lives there ')
        
h1 = Child()
h1.bike()       
    
# super() with __init__()
class Parent:
    def __init__(self):
        print('Parent constructor')
class Child(Parent):
    def __init__(self):
        super().__init__()
        print('Child constructor')   

obj = Child()

# super() with Parameters
class Parent:
    def __init__(self, name):
        self.name = name
        print('Good Morning')
        
class Child(Parent):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age
        print(f'{self.name} is {self.age} years old')
        
obj2 = Child('Aby',7)
print(obj2.name)
print(obj2.age)

