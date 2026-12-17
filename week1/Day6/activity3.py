# # 1. Student Marks Analyzer
# total_marks = []

# for i in range(1,6):
#     marks = int(input(f'Enter your marks for subject{i}: '))
#     total_marks.append(marks)

# total = sum(total_marks)
# avg = total / len(total_marks)
# highest = max(total_marks)
# lowest = min(total_marks)

# print(f'Total Marks: {total}')
# print(f'Avg Marks: {avg}')
# print(f'Highest Mark: {highest}')
# print(f'Lowest Mark: {lowest}')

# # 2. Employee Name Processing
# employees = []

# for i in range(1,6):
#     names = input(f'Enter employee{i} name: ')
#     employees.append(names)
# print(employees)
# print(len(employees))
# print(sorted(employees))
# # # sort


# # Reverse a word without using slicing
# word = 'Bluetooth'
# rev = []
# for i in range(len(word)-1,-1,-1):
#     rev += word[i]
    
# print(rev)

# # 3. Product Price Calculator
# total = 0
# num = int(input("Enter the no of products: "))
# for i in range(1,num):
#     price = int(input(f'Enter price of product {i}: '))
#     total += price
# print(f'Total Price: Rs{total}')

# # 4. Number Processing
# neg = int(input("Enter the a negative number: "))
# result = abs(neg)
# print(f'Absolute value is: {result}')

# # 5. 




# # 6. Palindrome Checker
# word = input('Enter a word: ')
# def palindrome(a):
#     return a == a[::-1]
# print(palindrome(word))

# # 7. Student Grade Calculator
# def grade():
#     marks = int(input('Enter your Marks: '))
#     if marks >= 90 and marks<=100:
#         return "A+"
#     elif marks >= 80 and marks<=89:
#         return 'A'
#     elif marks >= 70 and marks<=79:
#         return 'B'
#     elif marks >= 60 and marks<=69:
#         return 'C'
#     elif marks >= 0 and marks < 60:
#         return 'Failed'
#     else:
#         return "Invalid Marks"
# print(grade())

# # 8. Password Strength Checker
# # password = input('Enter Your Password: ')

# # def password():
# #     if password.len() < 8:
# #         print('Minimum 8 Characters required')
# #     elif 

# # 9. Shopping Discount Calculator
# def discount():
#     amount = int(input('Enter your Purchase Amount: '))
#     if amount > 5000:
#         result = amount * 20 / 100
#     elif amount > 3000:
#         result = amount * 10 / 100
#     else:
#         result = 0
    
#     final_amount = amount - result

#     print(f'Discount Amount: ₹{result}')
#     print(f'Final Amount: ₹{final_amount}')
# discount()

# 10.

# 11.Salary Increment
salaries = []
# for i in range (1,6):
#     salary = int(input(f'Enter salary of employee {i}: ')) 
#     salaries.append(salary)
    
# increased_salaries = list(map(lambda x:x * 1.10,salaries ))
# print("Original Salaries:", salaries)
# print("Increased Salaries:", increased_salaries)

# 12. Filter Eligible Students
# marks = []
# for i in range(1,6):
#     mark = int(input(f'Enter mark for student {i}: ')) 
#     marks.append(mark)
    
# passed_students = list(filter(lambda x : x >= 50, marks))
# print("Eligible marks :",passed_students)

# 13. Product Price Sorting
# products = []
# for i in range(1,6):
#     name = input(f"Enter product {i} name: ")
#     price = int(input(f"Enter price of {name}: "))
#     products.append({'Name':name,"Price":price})
        
# sorted_products = sorted()

# 14.Find Long Names
# names = []
# for i in range(1,6):
#     name = input(f"Enter product {i} name: ")
#     names.append(name)
    
# long_names = list(filter(lambda x : len(x) > 5, names))
# print(long_names)

# 15. Generate Invoice Numbers
# def invoice():
#     num = 1001
#     while True:
#         yield num
#         num += 1
        
# count = int(input('enter count of invoice: '))
# inv = invoice()

# for i in range(count):
#     print(next(inv))
    
# # 16. Generate Even Numbers
# def even():
#     num = 1
#     # num = 2
#     while True:
#             # yield num
#             # num += 2
            
#             if num % 2 == 0:
#                 yield num
#             num += 1
            
# limit = int(input('enter limit: '))  
# even_nums = even()

# for i in range(limit):
#     print(next(even_nums))
       
# # 17. Fibonacci Generator
# def fib():
#     a = 0
#     b = 1
#     while True:
#         yield a
#         a, b = b, a + b
        
# n = int(input("Enter limit: "))

# fibonacci = fib()

# for i in range(n):
#     print(next(fibonacci))
    
# 18. Generate Multiplication Table
# def mul(n):
#     for i in range(1,11):
#         yield n * i
        
# num = int(input("Enter a number: "))
# table = mul(num)

# for i in range(1,11):
#     print(next(table))

# 19. Transaction History Generator
# amounts = [1000, 2500, 500, 3000, 1500]
# def transactions(amounts):
#     for amount in amounts:
#         yield amount
# trans = transactions(amounts)

# for i in range(len(amounts)):
#     print(next(trans))

# 20. Login Activity Logger
def login(fun):
    def wrapper():
        print("Checking login details...")
        fun()
    return wrapper

@login
def user():
        print("User logged in successfully!")
user()  