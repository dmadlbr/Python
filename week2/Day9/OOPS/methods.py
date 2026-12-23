                        # Attributes
                        
# Class Attributes
class Student:
    college = "ABC College"

student1 = Student()
student2 = Student()

print(student1.college)
print(student2.college)

# Instance Attributes
class Employee:
    def __init__(self,name,age):
        self.name = name
        self.age = age
        
employee1 = Employee('Jacob',25)
employee2 = Employee('Ben',24)
print(employee1.name)
print(employee2.name)

                        # Methods
                        
# Instance Method - works with object-specific data (instance variables)
class Fruits:
    def __init__(self,name,color):
        self.name = name
        self.color = color
    def display(self):
        print(f'iam {self.name} and im {self.color} in color ')
    
fruit1 = Fruits('Apple','Red')
fruit1.display()

# Class Method - works with class-level data (class variables) 
# Remember: Class method = cls + @classmethod

            # - self means the current object.
            # - cls means the current class.
            
class School:
    school = 'ABC School'
    
    @classmethod
    def schoolName(cls):
        print(f'SCHOOL NAME: {cls.school}')
        
School.schoolName()

# 
class College:
    college = 'XYZ College'
    
    @classmethod
    def changeName(cls):
        cls.college = 'PQR College'
        print(f'Name changed: {cls.college}')   

College.changeName()  

# Static Method -  does not automatically receive self or cls,o perform a simple calculation not dependent on instance or class data.

class Calculator:
    @staticmethod
    def add(a, b):
        return a + b
    
result = Calculator.add(8,7)
print(result)

#    OR
# c = Calculator()
# print(c.add(50,50))