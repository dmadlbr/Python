balance = 10000000

# def balance():
#     global balance
#     print(f'Your Total Balance is {balance}')
    
def withdraw():
    global balance
    amount = int(input(f'Enter your Withdrawal amount: '))
    balance -= amount
    print('Withdrawal Successfull')
    print(f'Your Current Balance is : {balance}')
    
def deposit():
    global balance
    amount = int(input(f'Enter your Deposit amount: '))
    balance += amount
    print('Depositing Successfull')
    print(f'Your Current Balance is : {balance}')
        
    
while True:
    print('===== ATM =====')
    print('')
    print('1.Total Balance')
    print('2.Withdraw')
    print('3.Deposit')
    print('4.Exit')
    
    choice = input('Select your Choice: ')
    
    if choice == '1':
        print(f'Your Total Balance is {balance}')
    elif choice == '2':
        withdraw()
    elif choice == '3':
        deposit()
    elif choice == '4':
        print('Thank You for choosing us!')
        break
    else:
        print('Please Select a Valid Choice')
    