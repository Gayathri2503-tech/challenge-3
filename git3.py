import random


def play_game():
    choices = ["stone", "paper", "scissor"]

    userchoice = input("Enter your choice (stone/paper/scissor): ").lower()

    if userchoice not in choices:
        print("Invalid choice! Please choose from stone, paper, or scissor.")
        return

    computerchoice = random.choice(choices)

    print(f"\nYou chose: {userchoice}")
    print(f"Computer chose: {computerchoice}\n")

    if userchoice == computerchoice:
        print("It's a draw!")
    elif (userchoice == "stone" and computerchoice == "scissor") or \
            (userchoice == "scissor" and computerchoice == "paper") or \
            (userchoice == "paper" and computerchoice == "stone"):
        print("🎉 You win!")
    else:
        print("💻 Computer wins!")

play_game()
