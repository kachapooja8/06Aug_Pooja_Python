sub1=int(input("Enter mark of sub1:"))
sub2=int(input("Enter mark of sub2:"))
sub3=int(input("Enter mark of sub3:"))
sub4=int(input("Enter mark of sub4:"))

if sub1>=40 and sub2>=40 and sub3>=40 and sub4>=40:
    
    total=sub1+sub2+sub3+sub4
    print("Total marks:",total)

    per=total/4
    print("Percentage:",per)

    if per>=80:
        print("A grade")
    elif per>=70:
        print("B grade")
    elif per>=60:
        print("C grade")
    elif per>=50:
        print("D grade")
else :
    print("Fail")