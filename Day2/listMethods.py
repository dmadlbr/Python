# DATATYPES AND METHODS

# LIST METHODS
# --------------

#append() - add one element to the end of a list.
numbers = [1, 2, 3, 4]
numbers.append(5)
numbers.append("six")
numbers.append([7, 8, 'nine', 'ten'])
print(numbers)

# insert(index,element) - add an element to a particular index position. if there is no such index, the value will be appended to the end of list.
numbers.insert(6,7)
numbers.insert(15,1000)
numbers.insert(14,[8000,9000])
print(numbers)

# extend - add multiple elements
numbers.extend([11, 12, 13])
print(numbers)

# remove - remove first occurrence of the item
nums = [1,2,3,4,5,4,6,[7,8],7]
nums.remove(4)
nums.remove([7,8])
            # nums.remove([11]) --> valueError since 11 is not in the list
print(nums)

# pop(index) - remove and return element
fruits = ['apple', 'orange', 'strawberry']
x = fruits.pop(0)
print(x)
print(fruits)
# if no index is specified, pop removes the last element
fruits.pop()
print(fruits)

# clear() -  remove all elements
fruits.clear()
print(fruits)

# sort() - sort in place(ascending by default)
num2 = [100,40,7,8,44,966]
num2.sort()
print(num2)
num2.sort(reverse=True)  #descending order
print(num2)

# reverse() - reverse order
num3 = [99,44,88,77,99,33]
num3.reverse()
print(num3)

# count() - no of occurrence of an element
y = num3.count(99)
print(y)
print(num3)

                # --------------------------------------------------------------------
                
# Built-in Function

# len()
vegetables = ['Carrot', 'Beetroot', 'Cabbage']
print(len(vegetables))

# max()
num4 = [1,22,74,69,458,7,0,32]
print(max(num4))

# min()
print(min(num4))

# sum()
print(sum(num4))

# sorted() - sort elements by asc order
print(sorted(num4))