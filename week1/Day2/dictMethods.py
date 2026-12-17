user = {
    'Name' : 'Michelle',
    'Job' : 'Scientist',
    'Age' : 24
    }
        # if same keys are used, the last one will override the previous
print(user)
print(type(user))
        # accessing each keys
# print(user.Job) --> AttributeError
print(user['Job'])
user['Age'] = 23
print(user)
print(len(user))


# dict Methods
# --------------------

# keys() - get all the keys of the dict
keys = user.keys()
print(keys)
print(type(keys)) #list

# values() - get all the values of the dict
values = user.values()
print(values)
print(type(values)) #list

# items() - get key-value pairs
items = user.items()
print(items)
print(type(items)) #list of tuples

# get() - get values of the key
result = user.get('Name','No Name')
result2 = user.get('City','USA')
print(result)
print(result2)

# pop(key) - remove and returns the value
        # user.pop('Name') #--> remaining key-value pairs 
        # print(user)

        # x = user.pop('Name') #--> gets the removed value
        # print(x)

# update() - merge dictionaries

info = {
    'Workplace' : 'Berlin',
    'Language' : 'English',
}
user.update(info)
print(user)
            # OR
user.update({
            'City':'Frauhn'
            })
print(user)

# clear() - clears dic
info.clear()
print(info)
print(user)