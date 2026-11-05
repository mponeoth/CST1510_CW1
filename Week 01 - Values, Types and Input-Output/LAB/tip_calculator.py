
# Tip Calculator

# 1. Ask for the total bill
bill = float(input("What is the total bill? $"))

# 2. Ask for the number of people
people = int(input("How many people? "))

# 3. Ask for the tip percentage
tip = int(input("What percentage tip? "))

# 4. Calculate each person's payment
total = bill * (1 + tip / 100)

per_person = total / people

print(f"Each person should pay: ${per_person:.2f}")
