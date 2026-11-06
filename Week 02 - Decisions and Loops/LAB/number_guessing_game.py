
# Number Guessing Game

secret_number = 42
attempts = 0

print("Welcome to the Number Guessing Game!")

while True:
    guess = int(input("Guess the number: "))
    attempts += 1

    if guess > secret_number:
        print("Too high!")

    elif guess < secret_number:
        print("Too low!")

    else:
        print("Correct! Congratulations!")
        print(f"You guessed it in {attempts} attempts.")
        break
