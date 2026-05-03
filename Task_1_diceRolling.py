import random

while True:
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    total = die1 + die2
    
    print("You rolled:", die1, "and", die2)
    print("Total:", total)

    again = input("Roll again? (y/n): ")

    if again.lower() != "y":
        print("Thanks for playing!")
        break