# JSON Module Methods

# 1) json.dumps() - Converts a Python object into a JSON string, this process is called serialization.
import json

user = {
    'name' : 'Xavier',
    'age' : 45,
    'city' : 'Berlin'
    }

print(type(user))
result = json.dumps(user)
print(result)
print(type(result))

# 2) json.loads() - Converts a JSON string into a Python object, this process is called deserialization.
# import json

# greet = '"Iam working"'

# final = json.loads(greet)
# print(final)
# print(type(final))

# # ---eg2----
data = '{"name": "John", "age": 25}'
final2 = json.loads(data)
print(final2)
print(type(final2))
print(final2["age"])
