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

# add() - add an element
numbers = { 2, 3, 4, 5} 
numbers.add(50)
numbers.add(True)
numbers.add('goat')
print(numbers)

# update() - add multiple elements
numbers.update([6,7])
print(numbers)

# remove() - remove a specific element.if no such element,KeyError occurs
numbers.remove(True)
# numbers.remove(40) --> KeyError
print(numbers)

# discard() - remove a specific element and if no such element,it returns the original set ie,Error wont be there.
numbers.discard(4)
numbers.discard('ant')
print(numbers)

# clear() - clears the set
numbers.clear()
print(numbers)

# union() - combines two sets
set1 = {7,8,9,10}
set2 = {10,11,12,13}
x = set1.union(set2)
y=set2.union(set1)
print(x)

# intersection() - returns common elements
z = set1.intersection(set2)
print(z)

