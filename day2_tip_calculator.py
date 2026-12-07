#Day 2 Project: Tip Calculator
print("Welcome to the Tip Calculator")
total_bill = float(input("What was total bill $"))
tip_percent = float(input("What percentage tip would you like to give"))
num_people_split = int(input("How many people would like to split the bill?"))

total_bill += total_bill * (tip_percent*0.01)
per_person = round(total_bill / num_people_split, 2)

print(f"Each person should pay {per_person}")
