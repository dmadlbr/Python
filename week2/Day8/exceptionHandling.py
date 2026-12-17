# Eg.1
try:
    num = int(input('Enter a Number to find its double: '))
    result = num * 2
    print(result)
except:
    print('Error')
finally:
    print('Execution Completed')


# Eg:2
try:
    number = int(input('Enter a Number: '))
    result = 100 / number
    print(result)
except ZeroDivisionError:
    print('Cannot divisible by 0')
except ValueError:
    print('Please Enter a valid number')
else:
    print(f'The result after dividing by 100 is {number}')
finally:
    print('Execution Completed')
    
# Eg:3
try:
    age = int(input('Enter your age: '))
    print(age)
except ValueError:
    print('Invalid Age')
    
# raise()
# age = int(input('Enter your age: '))
# if age <= 0:
#     raise ValueError('Enter a valid age')

# age2 = int(input('Enter your age check you are eligible to vote: '))
# if age2 < 18:
#     raise ValueError('You must be 18 or older')
# print('Access granted')

# raise in function
def withdrawal(amount):
    if amount <= 0:
        raise ValueError('Amount must be greater than 0')
    print('Withdrawal successfull')
withdrawal(5)
    # OR
# def withdrawal():
#     amount = int(input('Enter your amount'))
#     if amount <= 0:
#         raise ValueError('Amount must be greater than 0')
#     print('Withdrawal successfull')
# withdrawal()
    
# in try,except using as
try:
    name = 'Alex'
    if name != 'Paul':
        raise ValueError('Name is not correct')
except ValueError as error:
    print('ERROR:', error)
