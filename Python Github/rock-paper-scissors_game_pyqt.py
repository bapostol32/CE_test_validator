import random
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QMessageBox

class RockPaperScissorsGame(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        # Set up the main window
        self.setWindowTitle("Rock-Paper-Scissors Game")
        self.setGeometry(100, 100, 400, 300)

        # Create a vertical layout
        layout = QVBoxLayout()

        # Add a label
        self.label = QLabel("Choose Rock, Paper, or Scissors:", self)
        self.label.setStyleSheet("font-size: 16px;")
        layout.addWidget(self.label)

        # Add buttons for Rock, Paper, and Scissors
        rock_button = QPushButton("Rock", self)
        rock_button.clicked.connect(lambda: self.play_game("rock"))
        layout.addWidget(rock_button)

        paper_button = QPushButton("Paper", self)
        paper_button.clicked.connect(lambda: self.play_game("paper"))
        layout.addWidget(paper_button)

        scissors_button = QPushButton("Scissors", self)
        scissors_button.clicked.connect(lambda: self.play_game("scissors"))
        layout.addWidget(scissors_button)

        # Add an Exit button
        exit_button = QPushButton("Exit", self)
        exit_button.clicked.connect(self.close)
        layout.addWidget(exit_button)

        # Set the layout for the main window
        self.setLayout(layout)

    def play_game(self, user_choice):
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

        # Show the result in a message box
        QMessageBox.information(self, "Result", result)

# Run the application
if __name__ == "__main__":
    app = QApplication(sys.argv)
    game = RockPaperScissorsGame()
    game.show()
    sys.exit(app.exec_())