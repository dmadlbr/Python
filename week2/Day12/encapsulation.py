# Access conventions / Access modifiers  
    # A. Public Attributes
class Student():
    def __init__(self):
        self.name = 'Ben'
        print(f'Iam {self.name}')
    
stu = Student()
print(stu.name)

    # B. Protected Attributes
class Teacher():
    def __init__(self):
        self._age = 50 #_age indicates protected attribute
        print(f'Teacher is {self._age} years old')
        
teacher1 = Teacher()
print(teacher1._age)
        
    # C. Private Attributes
class Employee():
    def __init__(self):
        self.__salary = 80000
        print(f'Her salary is {self.__salary}') #__salary indicates private attribute
       
employee1 = Employee()
# print(employee1.__salary) ->  Attribute error bcoz cant access a private attribute outside that class



# Getter and Setter 
class Principal():
    def __init__(self):
        self.__salary = 100000
    def get_salary(self):
        return self.__salary
    def set_salary(self, new_salary):
        self.__salary = new_salary
        
principal1 = Principal()
print(principal1.get_salary())
principal1.set_salary(125000)
print(principal1.get_salary())