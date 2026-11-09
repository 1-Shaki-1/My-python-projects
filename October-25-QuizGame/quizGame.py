import tkinter as tk
import json 
with open("questions.json", "r") as f:
    quiz_data = json.load(f)

window = tk.Tk()

class QuizGame:
    def __init__(self):
        self.window = window
        self.window.title("Quiz Game")
        self.window.geometry("640x480")

        first_question = quiz_data[0]["question"]
     
        welcome = tk.Label(self.window, text="Quiz Game")
        welcome.pack(padx=20, pady=0)
        welcome.config(font=("Arial", 24, "bold"))

        self.progress_label = tk.Label(self.window, text="Progress: 0/10")
        self.progress_label.pack(padx=20, pady=10)

        self.score = tk.Label(self.window, text="Score: 0")
        self.score.pack(padx=20, pady=10)

        self.question_label = tk.Label(self.window, text=first_question)
        self.question_label.pack(padx=20, pady=10)

        self.choice1_button = tk.Button(self.window, text="Choice 1")
        self.choice1_button.pack(padx=20, pady=5)

        self.choice2_button = tk.Button(self.window, text="Choice 2")
        self.choice2_button.pack(padx=20, pady=5)

        self.choice3_button = tk.Button(self.window, text="Choice 3")
        self.choice3_button.pack(padx=20, pady=5)

        self.choice4_button = tk.Button(self.window, text="Choice 4")
        self.choice4_button.pack(padx=20, pady=5)

        self.next_button = tk.Button(self.window, text="Next Question")
        self.next_button.pack(padx=20, pady=10)



quiz_game = QuizGame()



# NEXT STEPS/ HOMEWORK:
# Create JSON file for questions and answers
# Give basic UI for question and answer box
# Try to display questions and answers from JSON file
# Move score and progress labels side by side 
# Space out next button and choices



# Teach github next week

# What is a virtual environment? 
# What is the difference between git, github and CI/CD?

# TERMINAL COMMANDS:

# Command    Definition
# mkdir <name>    Make a new folder
# cd <name>    Go into a folder
# cd ..    Go back up one folder
# ls    List the files in this folder
# cat <file>    Show what’s inside a file

# Document this in a README file
# Watch github and CICD tutorial on youtube, take notes 


quiz_game.window.mainloop()