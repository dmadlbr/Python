# slicing --> list[start:stop:step]
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(numbers[0:6]) #element from 0th index to 5th index
print(numbers[1:5]) #element from 1st index to 4th index
print(numbers[:2])  #element from first index to 1st index
print(numbers[5:])  #element from 5th index to last index

    # step - skip, (::2 --> skips one element, by default)
numbers2 = [1,2,3,4,5]
print(numbers2[0:6:2])
print(numbers2[::2])
print(numbers2[::3]) #--> skips 2 elements


# Negative indexing - indexing starts from the last element(__,-1,-2,....)
     #skips the starting element too (like we skip the last element in normal indexing) 
numbers3 = [1,2,3,4,5,6,7,8,9,10]
print(numbers3[-5:])
print(numbers3[:-2])
 