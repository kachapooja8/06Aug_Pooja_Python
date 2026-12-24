n1=int(input("Enter no1:"))
n2=int(input("Enter no2:"))
n3=int(input("Enter no3:"))

if n1>n2 and n1>n3:
    print("no1 is maximum")
elif n2>n1 and n2>n3:
    print("no2 is maximum")
else:
    print("no3 is maximum")