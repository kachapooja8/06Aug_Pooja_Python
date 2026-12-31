bill=0
tiffin=0

while True:
    if tiffin<=20 or tiffin>=10:
        pass
    # bulk discount to be added later
        print("========================")
        name=input("Enter your name:")
        print()

        if name=="stop" :
            break

        print("1.Regular 60rs")
        print("2.Jain 70rs")
        print("3.Special 90rs")
        ch=int(input("Enter your choice:"))

        if ch==1:
            price=60
            print("Your choice is regular")
            print()
        elif ch==2:
            price=70
            print("Your choice is jain")
            print()
        elif ch==3:
            price=90
            print("Your choice is special")
            print()
        else:
            print("Invalid choice")
            continue

        tiffin+=int(input("Enter num of tiffins:"))
        print()
        bill+=price*tiffin
        
    else:
        print("Kitche is full")
        break

print("===============================")
print(f"Total tiffins ordered:{tiffin}")
print(f"Total bill is:{bill}")

"""
#output
========================
Enter your name:asha

1.Regular 60rs
2.Jain 70rs
3.Special 90rs
Enter your choice:1
Your choice is regular

Enter num of tiffins:3

========================
Enter your name:ravi

1.Regular 60rs
2.Jain 70rs
3.Special 90rs
Enter your choice:9
Invalid choice
========================
Enter your name:mehul

1.Regular 60rs
2.Jain 70rs
3.Special 90rs
Enter your choice:2
Your choice is jain

Enter num of tiffins:12

========================
Enter your name:stop

===============================
Total tiffins ordered:15
Total bill is:1230
"""