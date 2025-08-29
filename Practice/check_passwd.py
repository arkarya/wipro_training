import re

password = input("Enter password: ")
uppercase = lowercase = digit = special = False
for char in password:
        lowercase = re.search(r'[a-z]', char)
        uppercase = re.search(r'[A-Z]', char)
        digit = re.search(r'[0-9]', char)
        special = re.search(r'[^a-zA-Z][^0-9]', char)

if uppercase and lowercase and digit and special:
    print("Strong Password")
else:
    print("Weak Password")