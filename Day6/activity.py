# 1.
for i in range(1,11):
    print(i)
    
# 2.
for i in range(10,0,-1):
    print(i)
    
# 3.
for i in range(1,51):
    if(i % 2 == 0):
        print(i)
    
# 4.
sum = 0
for i in range(1,101):
    sum += i
    
print(sum)

# 5.
word = input("enter a string: ")
for letter in word:
    print(letter)
    
# 6.
num = int(input("enter a number: "))
fact = 1
for i in range(1, num+1):
    fact *= i
print(fact)

# 7.
num2 = int(input("enter a number: "))
mul = 1
for i in range(1, 11):
    mul = num2 * i
    print(mul)
    
# 8.
count = 0
word2 = input("enter a string: ")
for letters in word2:
    if letters in 'aeiouAEIOU':
        count = count + 1
print(count)

# 9.
for i in range(1,21):
    if i % 3 == 0:
        continue
    print(i)
    
# 10.
for i in range(1,20):
    if i == 10:
        break
    print(i)
        
# 11.
def largest(a,b):
    if a>b:
        print(f'{a} is greatest')
    else:
        print(f'{b} is greatest')
largest(5,6)

# 12.
pattern = [1, 2, 1, 2, 3]
for i in pattern:
    print("*" * i)
    
for i in range(1,21):
    print(i)
    if i == 10:
        break
