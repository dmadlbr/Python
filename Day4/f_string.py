Course = 'Python'
Year = 2026
print('Learn', Course)
print('Learn' + Course)
print(f'Learn {Course} in {Year}')

user =  {
    "Name" : "Django",
    "City" : "California"
}

print(f"My Name is {user['Name']} and I'm from {user['City']}")
print(f'My Name is {user['Name']} and I"m from {user['City']}')


# input
Job = input('Enter your Dream Job: ')
print(Job)
Age = input('Enter your age: ')
print(Age)
print(f"My Dream Job is {Job} and iam {Age} years old")

# Eg1
#            [int conversion is needed,otherwise error bcz input accepts string]
bank_balance = 15000
deposit_amt = int(input("Enter your deposit amount: "))
total_balance = deposit_amt + bank_balance
print(f"Your Total Balance is {total_balance}")