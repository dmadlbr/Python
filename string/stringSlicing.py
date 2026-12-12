text = 'Python Programming'
print(text[0:2])
print(text[:])
print(text[:5])
print(text[0:5:2])
print(text[::2])
print(text[::-1])
print(text[9::-1])

# palindrome
word = 'malayjsjalam'
def pali():
    a = word[:]
    b= word[::-1]
    if a == b:
        print('palindrome')
    else:
        print('not')
pali()

def palindrome(a):
    return a == a[::-1]
print(palindrome(word))