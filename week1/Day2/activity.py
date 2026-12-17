# -------------     ACTIVITY 1       ------------------
# 1. Add Elements
numbers = [10, 20, 30]
numbers.append(40)
numbers.append('PYTHON')
print(numbers)

# 2. Insert Elements
numbers2 = [10, 20, 30, 40]
numbers2.insert(0,100)
numbers2.insert(2,500)
print(numbers2)

# 3. Extend a List
list1 = [1, 2, 3]
list2 = [4, 5, 6]
list1.extend(list2)
print(list1)

# 4. Remove Elements
nums = [10,20,30,20,40,20]
nums.remove(20)
print(nums)

# 5. Pop Elements
nums2 = [100,200,300,400,500]
nums2.pop()
nums2.pop(1)
print(nums2)

# 6. Clear a list
names=['deepa','sheela','rohith','kiran','elizabeth']
names.clear()
print(names)

# 7. Sort a list
nums3=[45,12,89,23,67,5]
nums3.sort()
print(nums3)
nums3.sort(reverse=True)
print(nums3)

# 8. Reverse a list
nums4 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
nums4.reverse()
print(nums4)

# 9.Count Occurence
nums5 = [10,20,10,30,10,40,20]
c = nums5.count(20)
print(c)
d = nums5.count(10)
print(d)


# -------------     ACTIVITY 2      ------------------

# 10. Basic Slicing
nums6 = [10,20,30,40,50,60,70,80]
print(nums6[0:3])
print(nums6[2:6])
print(nums6[0:5])
print(nums6[4:])
print(nums6[0:])

# 11. Slicing with Step
print(nums6[::2])
print(nums6[::3])
print(nums6[::-1])
print(nums6[1::2])

# 13. Negative Indexing
names =['john','david','alex','peter','rahul','sam']
# print(names[:-1])
# print(names[-3:])
print(names[0:-1])
print(names[-2:-5:-1])


# -------------     ACTIVITY 3      ------------------

# 14. Number analysis
nums7 = [45,12,89,23,67,5,100]
print(len(nums7))
print(max(nums7))
print(min(nums7))
print(sum(nums7))
print(sorted(nums7))

# 15. Student Marks
marks=[47,50,43,42,41]
total_students= len(marks)
total_marks=sum(marks)
avg=(total_marks/total_students)
print(avg)

# -------------     ACTIVITY 4      --------------------

# 16. Add elements to set
set1={10,20,30,10,20,40,50,30}
set1.add(40)
set1.add(50)
print(set1)

# -------------     ACTIVITY 5     ----------------------

# 19. Index Method
fruits=('apple','banana','orange','mango','banana')
print(fruits.index('apple'))
print(fruits.index('banana'))
print(fruits.index('orange'))

# -------------     ACTIVITY 6 (MINI CHALLENGE)     ----------------------

# 20. Remove duplicates
nums8=[10,20,10,30,20,40,30,50]
new_set=set(nums8)
result=list(new_set)
print(result)

# 21. Shopping list
items=['shoes','socks','watch','books','pen']
items.insert(0,'bag')
print(items)
items.extend(['fruits','vegetables'])
print(items)
items.remove('socks')
print(items)
items.sort()
print(items)
print(len(items))

# 22. Student mark analysis
marks1=[45,78,90,56,78,89,35,90,67]
marks1.sort(reverse=True)
print(marks1[0:3])
set_1=set(marks1)
print(set_1)

# 23. Employee data
emp=['michael','chris','joe','emily','tiara','kevin','martha','paulo','kenny']
print(emp[0:5])
print(emp[-3:])
emp.append('joan')
print(emp)
emp.remove('tiara')
emp.reverse()
print(emp)
print(len(emp))