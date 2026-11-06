
import random

class Hand:
    def __init__(self):
        self.cards = []

    def add_card(self):
        """Add a random card to the hand."""
        cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
        card = random.choice(cards)
        self.cards.append(card)

    def score(self):
        """Return the Blackjack score of the hand."""
        total = sum(self.cards)

        if total == 21 and len(self.cards) == 2:
            return 0

        while total > 21 and 11 in self.cards:
            total -= 10
            ace_index = self.cards.index(11)
            self.cards[ace_index] = 1

        return total


# Test the Hand class
test_hand = Hand()
test_hand.add_card()
test_hand.add_card()

print("Cards:", test_hand.cards)
print("Score:", test_hand.score())


# Create the player and computer hands
user_hand = Hand()
computer_hand = Hand()



# STEP 7 - GAME LOOP

user_hand = Hand()
computer_hand = Hand()

# Deal two cards to each player
for _ in range(2):
    user_hand.add_card()
    computer_hand.add_card()

# Player's turn
while user_hand.score() != 0 and user_hand.score() <= 21:
    print(f"Your cards: {user_hand.cards}")
    print(f"Your score: {user_hand.score()}")
    print(f"Dealer's first card: {computer_hand.cards[0]}")

    choice = input("Another card? Type 'y' or 'n': ").lower()

    if choice == "y":
        user_hand.add_card()
    else:
        break

# Dealer's turn: draw until at least 17
if user_hand.score() <= 21 and user_hand.score() != 0:
    while computer_hand.score() != 0 and computer_hand.score() < 17:
        computer_hand.add_card()



# STEP 8 - COMPARE SCORES

def compare(user_score, computer_score):
    """Compare Blackjack scores and return the result."""
    if user_score == computer_score:
        return "Draw!"
    elif computer_score == 0:
        return "Dealer has Blackjack. You lose!"
    elif user_score == 0:
        return "Blackjack! You win!"
    elif user_score > 21:
        return "You went over 21. You lose!"
    elif computer_score > 21:
        return "Dealer went over 21. You win!"
    elif user_score > computer_score:
        return "You win!"
    else:
        return "You lose!"


print(f"Your final cards: {user_hand.cards}")
print(f"Dealer's final cards: {computer_hand.cards}")

result = compare(user_hand.score(), computer_hand.score())
print(result)
