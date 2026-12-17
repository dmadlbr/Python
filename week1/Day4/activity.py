# # 1.
name = input("Enter your name: ")
age = input("Enter your age: ")
city = input("Enter your city: ")

print(f'Hello {name}')
print(f'You are {age} years old')
print(f'You are from {city}') 

# # 2.
num1 = int(input("Enter first no"))
num2 = int(input("Enter second no"))
print(f'the sum is {num1 + num2}')
print(f'the difference is {num1 - num2}')
print(f'the product is {num1 * num2}')
print(f'the quotient is {num1 / num2}')
print(f'the modulus is {num1 % num2}')

# 3.
num = int(input("Enter your number: "))
if num % 2 == 0:
    print(f'{num} is even')
else:
    print(f'{num} is odd')
    
# # 4.
if num > 0:
    print(f'{num} is positive')
elif num <0 :
    print(f'{num} is negative')
else:
    print(f'Zero')
    
# # 5. 
age = int(input("Enter your age: "))
if age >= 18:
    print('You can Vote')
else:
    print("You can't Vote")
    
# # 6. 
a = int(input("Enter first no"))
b = int(input("Enter second no"))
if a == b:
    print('Both are equal')
elif a > b:
    print(f'{a} is greater than {b}')
else:
    print(f'{b} is greater than {a}')
    
# # 7. 
mark = int(input('Enter your marks: '))
if mark >= 40:
    print('Pass')
else:
    print('Fail')

# 8. 
p = int(input("Enter first no: "))
q = int(input("Enter second no: "))
r = int(input("Enter third no: "))
if p>=q and p>=r:
    print(f'{p} is greater than both numbers')
elif q>=r and q>=p:
    print(f'{q} is greater than both numbers')
else:
    print(f'{r} is greater than both numbers')

# # 9. 
stu_mark = int(input('Enter your marks: '))

if stu_mark < 0 or stu_mark > 100:
    print('Invalid Mark')
elif stu_mark >= 90:
    print('A+ Grade')
elif stu_mark >= 80:
    print('A Grade')
elif stu_mark >= 70:
    print('B Grade')
elif stu_mark >= 60:
    print('C Grade')
elif stu_mark >= 50:
    print('D Grade')
else:
    print('Failed')
    
# # 10.
consumer = input("Enter your name: ")
units = int(input("Enter Electricity units used: "))

if units <= 100:
    bill = units * 2
elif units <= 200:
    bill = (100 * 2) + (units - 100) * 3
elif units <= 300:
    bill = (100 * 2) + (100 * 3) + (units - 200) * 5
else:
    bill = (100 * 2) + (100 * 3) + (100 * 5) + (units - 300) * 7

print("\n----- Electricity Bill -----")
print("Customer Name:", consumer)
print("Units Consumed:", units)
print("Total Bill: ₹", bill) 
    
# 11. 
user = input("Enter your username: ")
password = input("Enter your password: ")

if user =='admin' and password == 'python123':
    print("LOGIN SUCCESSFULL")
else:
    print("INVALID USERNAME OR PASSWORD ")
    
# 12.
number = int(input('enter your number: '))
if number % 3 == 0 and number % 5 ==0:
    print(f'{number} is divisible by 3 and 5')
elif number % 3 == 0:
     print(f'{number} is divisible by 3' )
elif number % 5 == 0:
    print(f'{number} is divisible by 5') 
else:
    print(f'{number} is not divisible by 3 and 5')
    
# 13.
acc_bal = int(input("Enter account balance: "))
withdrawal_amt = int(input("Enter amt: "))
balance = acc_bal - withdrawal_amt
if withdrawal_amt <= 0:
    print("Invalid Amount")
elif withdrawal_amt > acc_bal:
    print("Insufficient Balance")
else:
    print(f'{withdrawal_amt} is deducted.Your current balance is {balance}')
    
# 14.
angle1 = int(input('enter your first angle'))
angle2 = int(input('enter your second angle'))
angle3 = int(input('enter your third angle'))
 
if angle1 + angle2 + angle3 != 180 or angle1 <= 0 or angle2 <= 0 or angle3 <= 0:
    print("INVALID TRIANGLE")
elif angle1 == angle2 == angle3:
    print("EQUILATERAL TRIANGLE")
elif angle1 == angle2 or angle2 == angle3 or angle3 == angle1:
    print("ISOSCELES TRIANGLE")
else:
    print("SCALENE TRIANGLE")
