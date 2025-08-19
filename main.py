# This is a simple game: Ants, Humans, and Elephants
import random as r

# Main Program
def match_generator(option):
    computer_number: int = r.randint(1, 3)
    if computer_number == option:
        print("Result: It's a draw!")
    elif (computer_number == 1 and option == 2) or (computer_number == 2 and option == 3) or (computer_number == 3 and option == 1):
        print("Result: You lose!")
    else:
        print("Result: You win!")

print("=== Ants, Humans, and Elephants Game ===")
while True:
    try:
        userChoice = int(input(
            "Please choose your option:\n"
            "1. Ants\n"
            "2. Elephants\n"
            "3. Humans\n"
            "Enter the number of your choice: "
        ))
        if userChoice not in [1, 2, 3]:
            print("Invalid choice! Please enter 1, 2, or 3.\n")
            continue
        else:
            match_generator(userChoice)
            nextGame: str = input("Would you like to play again? (y/n): ")
            if nextGame.strip().lower() == 'y':
                print("\n")
                continue
            elif nextGame.strip().lower() == 'n':
                print("Thank you for playing! Goodbye!")
                break
            else:
                print("Invalid input! Please enter 'y' for yes or 'n' for no.\n")
                continue
    except ValueError:
        print("Invalid input! Please enter a number (1, 2, or 3).")