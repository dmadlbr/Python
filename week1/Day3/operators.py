# 1. Arithmetic Operators
a = 7
b = 9

print(a + b) 
print(a - b)
print(a * b)
print(a / b)
print(a % b) 
print( a // b) #Floor Division
print(a ** b)  #Exponential
# print(10 + '10') #error


# 2. Assignment Operators
c = 8
c += 10
c -= 1 
c *= 2
c //= 1
c %= 5 
print(c)

# 3. Comparison Operators
print(10 == 10)
print(10 == '10')
print(str(10) == '10')
print(10 != 10)
print(10 != '10')
print(10 > 5 < 10)
print(10 < 5 > 10)
print(False > True)
print(True > False)

# 5. Logical Operators
print(10 > 5 and 5 > 1)
print(10 > 8 or 8 < 1)
print(not True)
print(not 7 > 8)
print(not 7 and not 8 > 4)

# 6. Identity Operator
u = [1, 2, 3]
v = [1, 2, 3]
print(u == v)
print(u is v)

m = [1, 2, 3]
n = m
print(m == n)
print(m is n)

i = [1, 2, 3]
j = [1, 2, 3]
i.append(4)
print(i == j)
print(i is j)

k = [1, 2, 3]
l = k
l.append(5)
print(l,k)
print(l == k)
print(l is k)


num1 = 10
num2 = 5
print(num1 is num2)
print(num1 is not num2)

# 7. Membership Operators
fruits = ['kiwi', 'pappaya', 'guava']
print('pear' in fruits) #false
print('kiwi ' in fruits) #false
print('Kiwi' not in fruits) #true

greet = 'Good Morning'
print(' ' in greet) #true
