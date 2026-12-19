dis=float(input("Enter railway journey distance in km:"))
cls=input("Enter railway fare class(SL,3A,2A):")
age=int(input("Enter age:"))

if dis <= 0:
    print("Error: Distance must be greater than 0 km.")

elif dis > 3000:
    print("Error: Distance cannot exceed 3000 km.")

elif age < 1 or age > 120:
    print("Error: Age must be between 1 and 120.")

elif cls == "SL":
    base_fare=dis*0.80

    if age>=60:
        concession=base_fare*0.40
    elif age<12:
       concession=base_fare*0.50
    else:
       concession=0

    final_fare=base_fare-concession

    print("\n===== RAILWAY TICKET =====")
    print("Class:", cls)
    print("Distance:", dis, "km")
    print("Age:", age)
    print("Base Fare: ₹", base_fare)
    print("Concession: ₹", concession)
    print("Final Fare: ₹", final_fare)
    print("==========================")

elif cls == "3A":
    base_fare=dis*2.10
    concession=0
    final_fare=base_fare

    print("\n===== RAILWAY TICKET =====")
    print("Class:", cls)
    print("Distance:", dis, "km")
    print("Age:", age)
    print("Base Fare: ₹", base_fare)
    print("Concession: ₹", concession)
    print("Final Fare: ₹", final_fare)
    print("==========================")
    
elif cls == "2A":
    base_fare=dis*3.00
    concession=0
    final_fare=base_fare

    print("\n===== RAILWAY TICKET =====")
    print("Class:", cls)
    print("Distance:", dis, "km")
    print("Age:", age)
    print("Base Fare: ₹", base_fare)
    print("Concession: ₹", concession)
    print("Final Fare: ₹", final_fare)
    print("==========================")
else:
    print("Invalid input")


#output - 1
"""
Enter railway journey distance in km:250
Enter railway fare class(SL,3A,2A):SL
Enter age:65

===== RAILWAY TICKET =====
Class: SL
Distance: 250.0 km
Age: 65
Base Fare: ₹ 200.0
Concession: ₹ 80.0
Final Fare: ₹ 120.0
==========================
"""

#output - 2
"""
Enter railway journey distance in km:100  
Enter railway fare class(SL,3A,2A):SL
Enter age:8

===== RAILWAY TICKET =====
Class: SL
Distance: 100.0 km
Age: 8
Base Fare: ₹ 80.0
Concession: ₹ 40.0
Final Fare: ₹ 40.0
==========================
"""

#output - 3
"""
Enter railway journey distance in km:400
Enter railway fare class(SL,3A,2A):3A
Enter age:35

===== RAILWAY TICKET =====
Class: 3A
Distance: 400.0 km
Age: 35
Base Fare: ₹ 840.0
Concession: ₹ 0
Final Fare: ₹ 840.0
==========================
"""

#output - 4
"""
Enter railway journey distance in km:-50
Enter railway fare class(SL,3A,2A):2A
Enter age:30
Error: Distance must be greater than 0 km.
"""

#output - 5
"""
Enter railway journey distance in km:500
Enter railway fare class(SL,3A,2A):AC
Enter age:40
Invalid input
"""

