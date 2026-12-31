digit=0
uppercase=0
lowercase=0
special=0

password=input("Enter your password:")
print()
#print("Password length:",len(password))
print("First latter:",password[0])
print("Last latter:",password[-1])
print("Password backwords:",password[::-1])
print()
for char in password:
    if char.isdigit():
        digit+=1
    elif char.isupper():
        uppercase+=1
    elif char.islower():
        lowercase+=1
    else:
        special+=1

length=len(password)
print(f"Password length:{len(password)}")
print(f"Digits:{digit}")
print(f"Uppercase latter:{uppercase}")
print(f"Lowercase latter:{lowercase}")
print(f"Special characters:{special}")

if length>=8 and digit>=1 and uppercase>=1 and lowercase>=1 and special>=1:
    print("Password strength:strong")
elif length>=6 and digit>=1 and (uppercase>=1 or lowercase>=1):
    print("Password strength:medium")
else:
    print("Password strength:weak")

if length>=4:
    mask=password[:2]+"*"*(length-4)+password[-2:]
else:
    mask=password
print(f"Masked password:{mask}")


"""
#output-1
Enter your password:Tops@26

First latter: T
Last latter: 6
Password backwords: 62@spoT

Password length:7
Digits:2
Uppercase latter:1
Lowercase latter:3
Special characters:1
Password strength:medium
Masked password:To***26
"""

"""
output-2
Enter your password:tops2026

First latter: t
Last latter: 6
Password backwords: 6202spot

Password length:8
Digits:4
Uppercase latter:0
Lowercase latter:4
Special characters:0
Password strength:medium
Masked password:to****26
"""

"""
output-3
Enter your password:abcde

First latter: a
Last latter: e
Password backwords: edcba

Password length:5
Digits:0
Uppercase latter:0
Lowercase latter:5
Special characters:0
Password strength:weak
Masked password:ab*de
"""