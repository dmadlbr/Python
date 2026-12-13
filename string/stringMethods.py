sentence = 'i am playing FOOTball.'
print(sentence.upper())
print(sentence.lower())
print(sentence.capitalize())
print(sentence.title())
print(sentence.swapcase())
print(sentence.casefold())

word1 = 'HeLlo'
word2 = 'hello'
if word1.casefold() == word2.casefold():
    print(True)
else:
    print(False)
    
 
if word1.lower() == word2.lower():
    print(True)
else:
    print(False)
    

word3 = "Straße"
word4 = "STRASSE"
if word3.casefold() == word4.casefold():
    print(True)
else:
    print(False)
    
    
if word3.lower() == word4.lower():
    print(True)
else:
    print(False)
     

# print(word3.lower())
# print(word3.casefold())
# print(word4.lower())
# print(word4.casefold())

