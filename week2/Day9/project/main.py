import calculator

# # 1.Import the Entire Module
print(calculator.addition(8, 5))
print(calculator.square(6))

# 2.Import Specific Functions
from calculator import multiplication
print(multiplication(4,10))

# 3.Import with an Alias
import calculator as c
print(c.division(8, 2))
# from calculator import division as div
# print(div(16, 4))

# # 4. Import Everything(contents)
from calculator import *
print(subtraction(10, 3))


