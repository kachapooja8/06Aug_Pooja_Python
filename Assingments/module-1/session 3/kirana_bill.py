custname=input("Enter your name:")
itemnm=input("Enter item name:")
qty=int(input("Enter quantity:"))
price=float(input("Enter price:"))

amt=qty*price
gst=amt * 5 / 100
total=amt+gst


print('\n"Kirana Shop"\n')
print(f"Your name is {custname} item is {itemnm} and quantity is {qty} \n")
print("Price:\t\t",price)
print("GST 5%:\t\t",gst)
print("Total amount:\t",total)
print("Final Total (Whole Rupees):" + str(total))
print("---------------------------------")
print("Final Total (Whole Rupees):" + str(int(total)))

"""
Enter your name:pooja
Enter item name:milk
Enter quantity:2
Enter price:80

"Kirana Shop"

Your name is pooja item is milk and quantity is 2 

Price:           80.0
GST 5%:          8.0
Total amount:    168.0
Final Total (Whole Rupees):168.0
---------------------------------
Final Total (Whole Rupees):168
"""

#=====================================

"""
Enter your name:pooja
Enter item name:milk
Enter quantity:4
Enter price:80

"Kirana Shop"

Your name is pooja item is milk and quantity is 4 

Price:           80.0
GST 5%:          16.0
Total amount:    336.0
Final Total (Whole Rupees):336.0
---------------------------------
Final Total (Whole Rupees):336
"""