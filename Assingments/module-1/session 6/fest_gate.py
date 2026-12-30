cnt=0
name=input("Enter your name(or done to stop):")
while name!="done":
    cnt=cnt+1
    name=input("Enter your name:(or done to stop):")

print("Total visitors:",cnt)

print("======================")


secret_code="FEST26"
attempts=0
unlocked=False

while attempts<3 and unlocked==False:
    code=input("Enter volunteer code:")

    if code==secret_code:
        unlocked=True
    else:
        attempts=attempts+1

if unlocked:
    print("gate unlocked")
else:
    print("lock after 3 wrong attemps")
   


