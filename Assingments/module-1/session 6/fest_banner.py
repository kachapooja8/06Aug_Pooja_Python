rows=int(input("Enter number of rows(1-8):"))

i = 1
while i <= rows:
    j = 1
    while j <= i:
        print("*", end="")
        j = j + 1
    print()
    i = i + 1
print()
i = rows
while i >= 1:
    j = 1
    while j <= i:
        print("*", end="")
        j = j + 1
    print()
    i = i - 1

"""
output
-----------
Enter number of rows(1-8):4
*
**
***
****

****
***
**
*
"""