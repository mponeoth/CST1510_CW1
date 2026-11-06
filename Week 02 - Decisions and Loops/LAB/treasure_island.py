
print("Welcome to Treasure Island!")
print("Your mission is to find the treasure.")

choice1 = input("Left or right? ").lower()

if choice1 == "left":
    choice2 = input("Swim or wait? ").lower()

    if choice2 == "wait":
        choice3 = input("Red, blue or yellow door? ").lower()

        if choice3 == "yellow":
            print("You found the treasure! You win!")
        elif choice3 == "red":
            print("Burned by fire. Game Over!")
        elif choice3 == "blue":
            print("Eaten by a monster. Game Over!")
        else:
            print("Invalid door. Game Over!")

    else:
        print("Attacked by a crocodile. Game Over!")

else:
    print("Eaten by a dragon. Game Over!")
