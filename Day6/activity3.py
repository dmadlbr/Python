# 1. Student Marks Analyzer
total_marks = []

for i in range(1,6):
    marks = int(input(f'Enter your marks for subject{i}: '))
    total_marks.append(marks)

total = sum(total_marks)
avg = total / len(total_marks)
highest = max(total_marks)
lowest = min(total_marks)

print(f'Total Marks: {total}')
print(f'Avg Marks: {avg}')
print(f'Highest Mark: {highest}')
print(f'Lowest Mark: {lowest}')

# 2. Employee Name Processing
employees = []

for i in range(1,6):
    names = input(f'Enter employee{i} name: ')
    employees.append(names)
print(employees)
print(len(employees))
print(sorted(employees))
# # sort


# Reverse a word without using slicing
word = 'Bluetooth'
rev = []
for i in range(len(word)-1,-1,-1):
    rev += word[i]
    
print(rev)

# 3. Product Price Calculator
total = 0
num = int(input("Enter the no of products: "))
for i in range(1,num):
    price = int(input(f'Enter price of product {i}: '))
    total += price
print(f'Total Price: Rs{total}')

# 4. Number Processing
neg = int(input("Enter the a negative number: "))
result = abs(neg)
print(f'Absolute value is: {result}')

# 5. 




# 6. Palindrome Checker
word = input('Enter a word: ')
def palindrome(a):
    return a == a[::-1]
print(palindrome(word))

# 7. Student Grade Calculator
def grade():
    marks = int(input('Enter your Marks: '))
    if marks >= 90 and marks<=100:
        return "A+"
    elif marks >= 80 and marks<=89:
        return 'A'
    elif marks >= 70 and marks<=79:
        return 'B'
    elif marks >= 60 and marks<=69:
        return 'C'
    elif marks >= 0 and marks < 60:
        return 'Failed'
    else:
        return "Invalid Marks"
print(grade())

# 8. Password Strength Checker
# password = input('Enter Your Password: ')

# def password():
#     if password.len() < 8:
#         print('Minimum 8 Characters required')
#     elif 

# 9. Shopping Discount Calculator
def discount():
    amount = int(input('Enter your Purchase Amount: '))
    if amount > 5000:
        result = amount * 20 / 100
    elif amount > 3000:
        result = amount * 10 / 100
    else:
        result = 0
    
    final_amount = amount - result

    print(f'Discount Amount: ₹{result}')
    print(f'Final Amount: ₹{final_amount}')
discount()

# 10.