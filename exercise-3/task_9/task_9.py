import string
from collections import Counter

def Validation(password:str)->bool:
    if len(password)<8:
        return False

    lower = any(c.islower() for c in password)
    upper = any(c.isupper() for c in password)
    digits = any(c.isdigit() for c in password)
    special = any(c in string.punctuation for c in password)

    if not(lower and upper and digits and special):
        return False
    
    counter = Counter(password)
    if any(c > 2 for c in counter.values()):
        return False
    
    for i in range(len(password) - 2):
        a, b, c = password[i], password[i + 1], password[i + 2]
    
        if ord(b) == ord(a) + 1 and ord(c) == ord(b) + 1:
            return False
    
    return True

print(Validation("Aa1!bcde"))
print(Validation("Aa1!bxdE"))
print(Validation("AAAa1!bc"))
print(Validation("Aa1!xY9$"))