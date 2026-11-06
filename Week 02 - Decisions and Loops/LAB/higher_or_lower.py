
# Higher or Lower Game

account_a = "YouTube"
followers_a = 150000

account_b = "Instagram"
followers_b = 200000

while True:
    print("\nWelcome to Higher or Lower!")

    print(f"A: {account_a}")
    print(f"B: {account_b}")

    guess = input(
        "Who has more followers? A or B? "
        "(Type 'quit' to stop): "
    ).upper()

    if guess == "QUIT":
        print("Thanks for playing!")
        break

    if guess == "A" and followers_a > followers_b:
        print("Correct!")

    elif guess == "B" and followers_b > followers_a:
        print("Correct!")

    else:
        print("Wrong!")
