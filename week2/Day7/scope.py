# Local Variable
def Student():
    name = 'Mathew'
    print(name) #Local Variable
    
# print(name)  --> NameError - name is not defined
Student()

# Global SCope
age = 15        #   --> Global Variable
def details():
    mark = 50
    print(f'age is {age} and mark is {mark}')
    
details()


country = 'USA'
def emp():
    city = 'Kerala'
    country = 'India'
    print(city,country)
    
print(country)
emp()

# global keyword
count = 0
def update_count():
    count = 20
    print(count)
update_count()
print(count)

# with global
num = 10
def update_num():
    global num
    num += 55  # just an eg num = 55,...
    print(num)

update_num()
print(num)

