# Creating Set

my_set = {1, 2, 6, 6}
print(type(my_set))
print(my_set)

mixed_set = {False, 1, 'Apple', 3.14, True, 'hELLO', 0}
print(mixed_set)
print(type(mixed_set))

empty_set = set()
dict1 = {}
print(type(empty_set),type(dict1))

# list_to_set = set[(1,2,[4,5])]
# print(type(list_to_set))

# Set Methods
# ------------------

# add() --> add an element
numbers = { 2, 3, 4, 5} 
numbers.add(50)
numbers.add(True)
numbers.add('goat')
print(numbers)


