import random
choices = ["rock", "paper", "scissors"]

while True:
    user = input("Enter rock, paper, scissors or quit: ").lower()
    if user == "quit":
        print("Game exited.")
        break

    if user not in choices:
        print("Invalid choice, try again.")
        continue

    computer = random.choice(choices)
    print("Computer chose:", computer)

    if user == computer:
        print("It's a tie!")
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        print("You win!")
    else:
        print("You lose!")
