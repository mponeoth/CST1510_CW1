
# COFFEE MACHINE

# 1. Resources
resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100
}

# 2. Menu
MENU = {
    "espresso": {
        "ingredients": {"water": 50, "coffee": 18},
        "cost": 1.5
    },
    "latte": {
        "ingredients": {"water": 200, "milk": 150, "coffee": 24},
        "cost": 2.5
    },
    "cappuccino": {
        "ingredients": {"water": 250, "milk": 100, "coffee": 24},
        "cost": 3.0
    }
}


# 3-4. Report function
def report():
    for item, amount in resources.items():
        print(f"{item}: {amount}")


# 5-8. Check resources
def is_resource_sufficient(ingredients):
    for item, amount in ingredients.items():
        if amount > resources[item]:
            print(f"Sorry, there is not enough {item}.")
            return False

    return True


# 9-11. Make coffee
def make_coffee(drink_name, ingredients):
    for item, amount in ingredients.items():
        resources[item] -= amount

    print(f"Here is your {drink_name}. Enjoy!")




# 12. Turn the machine on
machine_on = True

# 13. Keep the machine running
while machine_on:

    # 14. Ask for a drink
    choice = input(
        "What would you like? "
        "(espresso/latte/cappuccino): "
    ).lower()

    # 15. Turn off the machine
    if choice == "off":
        machine_on = False

    # 16. Show remaining resources
    elif choice == "report":
        report()

    # 17. Find the selected drink
    else:
        drink = MENU.get(choice)

        # 18. Check if drink exists
        if drink is None:
            print("Sorry, that's not on the menu.")

        # 19. Check resources and payment
        elif is_resource_sufficient(drink["ingredients"]):

            print(f"Price: £{drink['cost']:.2f}")

            payment = float(input("How much are you paying? £"))

            if payment >= drink["cost"]:

                change = round(payment - drink["cost"], 2)

                print(f"Your change is £{change:.2f}")

                make_coffee(choice, drink["ingredients"])

            else:
                print("Sorry, that's not enough money. Money refunded.")
