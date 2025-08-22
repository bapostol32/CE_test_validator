import random
import tkinter as tk
from tkinter import messagebox

# Function to handle the game logic
def play_game(user_choice):
    # Computer randomly chooses rock, paper, or scissors
    computer_choice = random.choice(["rock", "paper", "scissors"])
    
    # Determine the result
    if user_choice == computer_choice:
        result = f"It's a tie! You both chose {computer_choice}."
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "paper" and computer_choice == "rock") or \
         (user_choice == "scissors" and computer_choice == "paper"):
        result = f"You win! Your choice ({user_choice}) beats the computer's choice ({computer_choice})."
    else:
        result = f"You lose! The computer's choice ({computer_choice}) beats your choice ({user_choice})."
    
    # Show the result in a messagebox
    messagebox.showinfo("Result", result)

# Function to exit the game
def exit_game():
    root.destroy()

# Create the main Tkinter window
root = tk.Tk()
root.title("Rock-Paper-Scissors Game")

# Add a label
label = tk.Label(root, text="Choose Rock, Paper, or Scissors:", font=("Arial", 14))
label.pack(pady=10)

# Add buttons for Rock, Paper, and Scissors
rock_button = tk.Button(root, text="Rock", font=("Arial", 12), command=lambda: play_game("rock"))
rock_button.pack(pady=5)

paper_button = tk.Button(root, text="Paper", font=("Arial", 12), command=lambda: play_game("paper"))
paper_button.pack(pady=5)

scissors_button = tk.Button(root, text="Scissors", font=("Arial", 12), command=lambda: play_game("scissors"))
scissors_button.pack(pady=5)

# Add an Exit button
exit_button = tk.Button(root, text="Exit", font=("Arial", 12), command=exit_game)
exit_button.pack(pady=20)

# Run the Tkinter event loop
root.mainloop()