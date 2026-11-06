
print("Welcome to Python Pizza!")

size = input("Choose pizza size (S/M/L): ").upper()
pepperoni = input("Add pepperoni? (Y/N): ").upper()
cheese = input("Add extra cheese? (Y/N): ").upper()

bill = 0

# Pizza size
if size == "S":
    bill = 15
elif size == "M":
    bill = 20
elif size == "L":
    bill = 25

# Pepperoni
if pepperoni == "Y":
    if size == "S":
        bill += 2
    elif size == "M" or size == "L":
        bill += 3

# Extra cheese
if cheese == "Y":
    bill += 1

print(f"Your final bill is: ${bill}.")
