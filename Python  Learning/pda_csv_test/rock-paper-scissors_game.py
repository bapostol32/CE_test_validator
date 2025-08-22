# Import the random module to allow the computer to make random choices
import random

# Start an infinite loop to keep the game running until the user decides to quit
while True:
    # Ask the user if they want to play the game
    user_input = input("Would you like to play rock, paper, scissors? (y/n): ").lower()
    
    # If the user wants to play
    if user_input == "y": 
        # The computer randomly chooses rock, paper, or scissors
        computer_input = random.choice(["rock", "paper", "scissors"])
        
        # Ask the user for their choice and convert it to lowercase
        user_input = input("Enter your choice (rock, paper, scissors): ").lower()
        
        # Validate the user's input to ensure it's one of the valid options
        if user_input not in ["rock", "paper", "scissors"]:
            print("Invalid input! Please enter rock, paper, or scissors.")
            continue  # Restart the loop if the input is invalid
        
        # If it's a tie
        if user_input == computer_input:
            print(f"It's a tie! You both chose {computer_input}.")
        
        # If the user wins
        elif (user_input == "rock" and computer_input == "scissors") or \
             (user_input == "paper" and computer_input == "rock") or \
             (user_input == "scissors" and computer_input == "paper"):
            print(f"You win! Your choice ({user_input}) beats the computer's choice ({computer_input}).")
        
        # If the user loses
        else:
            print(f"You lose! The computer's choice ({computer_input}) beats your choice ({user_input}).")
        
        # Ask the user if they want to play again
        user_input = input("Would you like to play again? (y/n): ").lower()
        
        # If the user wants to play again, continue the loop
        if user_input == "y":
            continue
        
        # If the user wants to quit, break the loop
        elif user_input == "n":
            print("Thanks for playing! Goodbye!")
            break
        
        # Handle invalid input for the play-again prompt
        else:
            print("Invalid input! Please enter 'y' or 'n'.")
    
    # If the user doesn't want to play at the start, exit the game
    elif user_input == "n":
        print("Thanks for playing! Goodbye!")
        break
    
    # Handle invalid input for the initial prompt
    else:
        print("Invalid input! Please enter 'y' to play or 'n' to quit.")


