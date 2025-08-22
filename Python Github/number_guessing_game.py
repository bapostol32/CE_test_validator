#Import random
import random
while True:
    # Print "Guess a number between 1 and 100"
    print("Guess a number between 1 and 100")
    
    # Generate a random number between 1 and 100
    magic_number = random.randint(1, 100)
    
    # Get user input
    try:
        user_input = input("Enter 'done' to exit or enter play to continue: ").lower()
        if user_input.lower() == "done":
            print("Exiting the game. Goodbye!")
            break
        elif user_input.lower() != "play":
            print("Invalid input! Please enter 'play' to continue or 'done' to exit.")
        user_guess = int(input("Enter your guess(number between 1 and 100): "))
        
        # Check if the guess is correct
        if user_guess == magic_number:
            print("Congratulations! You've guessed the right number.")
            break
        elif user_guess == "done":
            print("Returning to main menu.")
            continue
        elif user_guess < 1 or user_guess > 100:
            print("Wrong answer. Please enter a number between 1 and 100.")
        else:
            print(f"Wrong guess! The magic number was {magic_number}. Try again.")
    
    except ValueError:
        print("Invalid input! Please enter a valid integer.")
    continue

#While true
#print Guess number between 1 and 100
#magic_number = random.int(1,100)
#if user guesses right
#if user guesses wrong
#if incorrect input