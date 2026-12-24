dishes=[
    "veg sandwich",
    "masala dosa",
    "pav bhaji",
    "cheese pizza",
    "gujarati thali",
    "manchurian",
    "samosa",
    "cold coffee"
]

prices=[40,60,80,120,100,70,20,50]
count=0

for dish in dishes:
    count=count+1
    print(str(count)+"."+dish)
print("==============================")

total=0
costly_count=0

for price in prices:
    total=total+price

    if price>60:
        costly_count = costly_count + 1

print("total price:",total)
print("dishes above R.60:",costly_count)

print("==============================")
print("Weekly offer")

for day in range(1,7):
    dis=10+(day-1)*5
    print("Day:"+str(day)+" : "+str(dis)+" off")
print("==============================")

board_name = "Royal College Canteen"

vowel_count = 0
space_count = 0

for letter in board_name:
    if letter in "aeiouAEIOU":
        vowel_count = vowel_count + 1

    if letter == " ":
        space_count = space_count + 1

print("Board Name:", board_name)
print("Vowels:", vowel_count)
print("Spaces:", space_count)

"""
1.veg sandwich
2.masala dosa
3.pav bhaji
4.cheese pizza
5.gujarati thali
6.manchurian
7.samosa
8.cold coffee
==============================
total price: 540
dishes above R.60: 4
==============================
Weekly offer
Day:1 : 10 off
Day:2 : 15 off
Day:3 : 20 off
Day:4 : 25 off
Day:5 : 30 off
Day:6 : 35 off
==============================
Board Name: Royal College Canteen
Vowels: 8
Spaces: 2
"""