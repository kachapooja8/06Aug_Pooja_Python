fee = 1500
rate = 2.5
gym_name = "Fitness Club"
open_flag = True
workouts = ["Yoga", "Cardio", "Zumba"]

trainer = {
    "name": "Rahul",
    "age": 25
}

print("Fee:", type(fee))
print("Rate:", type(rate))
print("Gym Name:", type(gym_name))
print("Open Flag:", type(open_flag))
print("Workouts:", type(workouts))
print("Trainer:", type(trainer))

fee_copy = fee

print("ID of fee:", id(fee))
print("ID of fee_copy:", id(fee_copy))

fee_copy = 2000

print("After changing fee_copy:")
print("ID of fee:", id(fee))
print("ID of fee_copy:", id(fee_copy))