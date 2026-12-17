two = []
numbers = [1,2,3,4]
for num in numbers:
    num += 2
    two.append(num)
print(two)
                    # LIST COMPREHENSION 
# List Comprehension
# syntax: new_list = [expression for item in iterable]

nums = [1,2,3,4]
result = [item + 2 for item in nums]
print(result)

square = [item ** 2 for item in nums]    
print(square) 
    
# List Comprehension with Condition (if)
# syntax: new_list = [expression for item in iterable if condition]
odd = [item for item in nums if item % 2 == 1 ]
print(odd)

# List Comprehension with if-else
# syntax: new_list = [value_if_true if condition else value_if_false for item in iterable]
result = ['even' if num%2==0 else 'odd' for num in numbers]
print(result)

# swapping a and b
a = 5
b = 1

temp = a
a = b
b = temp 
print(a,b)


