# 1. if statement
if 4 > 5:
    print(False)

if True:
    print("You are right")
    
if []:
    print(False)
    
if " ":
    print(True)
    

# 2. if else 
age = int(input("Enter your age: "))
if age >= 18:
    print('You can Vote')
else:
    print("You can't Vote")
    
# 3. if elif else
mark = int(input('Enter your marks: '))
if mark > 90:
    print('A Grade')
elif mark > 80:
    print('B Grade')
elif mark > 70:
    print('C Grade')
elif mark > 60:
    print('D Grade')
else:
    print('Failed')
    
# 4. Nested if
username = input('Enter username: ')
password = input('Enter password: ')

if username == 'admin':
    if password == '12345':
        print('Login Successfull')
    else:
        print('Incorrect Password')
else:
    print('Incorrect Username')