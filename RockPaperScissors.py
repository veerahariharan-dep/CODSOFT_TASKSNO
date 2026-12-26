import random

print("================================")
print("     ROCK PAPER SCISSORS GAME")
print("================================")

user_score = 0
computer_score = 0

choices = ["rock", "paper", "scissors"]

while True:

    print("\nChoose your option:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    user_choice = input("\nEnter your choice: ").lower()

    if user_choice not in choices:
        print("Invalid choice! Please try again.")
        continue

    computer_choice = random.choice(choices)

    print("\nYour Choice:", user_choice)
    print("Computer Choice:", computer_choice)

    if user_choice == computer_choice:
        print("\nResult: It's a Tie!")

    elif (
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "scissors" and computer_choice == "paper") or
        (user_choice == "paper" and computer_choice == "rock")
    ):
        print("\nResult: You Win!")
        user_score += 1

    else:
        print("\nResult: Computer Wins!")
        computer_score += 1

    print("\n---------- SCORE BOARD ----------")
    print("Your Score:", user_score)
    print("Computer Score:", computer_score)
    print("---------------------------------")

    play_again = input("\nDo you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("\n================================")
        print("          FINAL SCORE")
        print("================================")
        print("Your Score:", user_score)
        print("Computer Score:", computer_score)

        print("\nThank you for playing!")
        break