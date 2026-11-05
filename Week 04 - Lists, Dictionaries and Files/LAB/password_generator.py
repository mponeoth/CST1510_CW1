
import random

# 1. Create lists
letters = list("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
numbers = list("0123456789")
symbols = ["!", "#", "$", "%", "&", "(", ")", "*", "+"]

# 2. Ask the user
nr_letters = int(input("How many letters? "))
nr_symbols = int(input("How many symbols? "))
nr_numbers = int(input("How many numbers? "))

# 3. Create an empty password
password = ""

# 4. Add random letters
for i in range(nr_letters):
    password += random.choice(letters)

# 5. Add random symbols
for i in range(nr_symbols):
    password += random.choice(symbols)

# 6. Add random numbers
for i in range(nr_numbers):
    password += random.choice(numbers)

# 7. Print the password
print(f"Your password is: {password}")


############################


import random

letters = list("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
numbers = list("0123456789")
symbols = ["!", "#", "$", "%", "&", "(", ")", "*", "+"]

nr_letters = int(input("How many letters? "))
nr_symbols = int(input("How many symbols? "))
nr_numbers = int(input("How many numbers? "))

# HARD VERSION

# 13. Create an empty list
password_list = []

# 14. Add random characters to the list
for i in range(nr_letters):
    password_list.append(random.choice(letters))

for i in range(nr_symbols):
    password_list.append(random.choice(symbols))

for i in range(nr_numbers):
    password_list.append(random.choice(numbers))

# 15. Shuffle the list
random.shuffle(password_list)

# 16-17. Build the password
password = ""

for char in password_list:
    password += char

# 18. Print the password
print(f"Your password is: {password}")

