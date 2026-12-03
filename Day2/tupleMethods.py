# Tuples
my_tuple=(1, 2, 3, 4, 5)
print(type(my_tuple))

mixed_tuple = ('Ball', 3.14, [22,44], 'Bat', (3+4j, 'Doll'), 'Cards', 'Cars')
print(type(mixed_tuple))

single = (1)
print(type(single))
single_tuple = (1,)
print(type(single_tuple))

# Negative Indexing
print(my_tuple[-1])

# Tuple Methods
# ---------------------------

# count()
numbers = [1, 2, 3, 4, 5, 1, 2, 3, 4, 6]
print(numbers.count(4))

# index() - find the first index of an element.if no element,ValueError
print(numbers.index(3))