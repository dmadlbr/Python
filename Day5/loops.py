# for loop
fruits = ['Berry', 'Pomegranate', 'Guava', 'Kiwi']
for fruit in fruits:
    print(fruit)

course = 'Python'
for values in course:
    print(values)
    
greet = 'Morning'
for item in greet:
    if item == 'n':
        print('yes')
    else:
        print('no')
        
# range(start,stop,step)
for i in range(11):
    print(i)
    
for i in range(3,11):
    print(i)
    
for i in range(2,10,3):
    print(i)
    
for i in range(10,1):
    print(i) #no output
    
# using negative step
for i in range(10,1,-1):
    print(i)
    
# convert range() into list
number = range(0,5)
print(list(number))

vegetables = ['Carrot', 'Potato', 'Beetroot']
for i in range(len(vegetables)):
    print(vegetables[i])
    
# in reverse
for i in range(len(vegetables)-1,-1,-1):
    print(vegetables[i])

word = 'python'
for i in range(len(word)-1,-1,-1):
    print(word[i],end='') #end='' prevents from moving to next line

# while loop
i = 5
while i >= 0:
    print(i)
    i -= 1
# loop control statements 
# break
for i in range(5,8):
    print(i)
    if i == 4:
        break

for i in range(5,10):
    print(i)
    if i == 7:
        break
    
# continue
for i in range(5):
    if i == 3:
        continue
    print(i)
    
# pass - used as a placeholder,when no actions are done like empty loops or functions etc
if True:
    pass

# Nested loop
for i in range(1,6):
    for j in range(5,11):
        print(i, j)
        
# pattern printing [5*5 square]
for i in range(5):
    for j in range(5):
        print("*", end='')
    print()