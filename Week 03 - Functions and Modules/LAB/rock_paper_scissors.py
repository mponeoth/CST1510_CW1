
import random

# 1. Computer makes a random choice
def get_computer_choice():
    number = random.randint(0, 2)

    if number == 0:
        return "rock"
    elif number == 1:
        return "paper"
    else:
        return "scissors"


# 2. Decide who wins
def decide_winner(user_choice, computer_choice):

    if user_choice == computer_choice:
        return "draw"

    elif (
        (user_choice == "rock" and computer_choice == "scissors")
        or (user_choice == "paper" and computer_choice == "rock")
        or (user_choice == "scissors" and computer_choice == "paper")
    ):
        return "user"

    else:
        return "computer"


# 3. Ask the user
user_choice = input(
    "Choose rock, paper or scissors: "
).lower()

# 4. Computer's choice
computer_choice = get_computer_choice()

print(f"Computer chose: {computer_choice}")

# 5. Find the winner
winner = decide_winner(user_choice, computer_choice)

print(f"Winner: {winner}")
