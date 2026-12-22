# Syntax:
# class ClassName:
#     # Attributes
#     # Methods

class Student:
    # attributes
    name = 'John'
    age = 22
    # methods
    def greet(self):  # self represents the current object
        print('Good Morning')
        
# calling attributes 
student1 = Student()
student2 = Student()
print(student1.age)
print(student2.name)

# calling methods
student1.greet()

class Employee:
    def emp(self,name):
        print(f'Employee name is {name}')
        print('Employee name:',name)
        
employee1 = Employee()
employee1.emp('Kernel')

employee2 = Employee()
employee2.emp('Thomas')

class Car():
    def carfunc(self,make,model): 
        print(f'My car is {model} by {make}')

car1 = Car()
car1.carfunc('BMW','M4') #Car.carfunc(car1, 'BMW', 'M4')
#                        self represents the current object. Python automatically passes the current object when calling an instance method.
