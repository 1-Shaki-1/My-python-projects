import tkinter as tk
import json 
with open("questions.json", "r") as f:
    quiz_data = json.load(f)

window = tk.Tk()

class QuizGame:
    def __init__(self):
        self.current_index = 0
        self.window = window
        self.window.title("Quiz Game")
        self.window.geometry("640x480")

        first_question = quiz_data[self.current_index]["question"]
        options = quiz_data[self.current_index]["options"]
     
        welcome = tk.Label(self.window, text="Quiz Game")
        welcome.pack(padx=20, pady=0)
        welcome.config(font=("Arial", 24, "bold"))

        self.progress_label = tk.Label(self.window, text="Progress: 1/3")
        self.progress_label.pack(padx=20, pady=10)

        self.score = tk.Label(self.window, text="Score: 0")
        self.score.pack(padx=20, pady=10)

        self.question_label = tk.Label(self.window, text=first_question)
        self.question_label.pack(padx=20, pady=10)

        self.choice1_button = tk.Button(self.window, text=options[0],command=lambda: self.option_selected(options[0]))
        self.choice1_button.pack(padx=20, pady=5)

        self.choice2_button = tk.Button(self.window, text=options[1],command=lambda: self.option_selected(options[1]))
        self.choice2_button.pack(padx=20, pady=5)

        self.choice3_button = tk.Button(self.window, text=options[2],command=lambda: self.option_selected(options[2]))
        self.choice3_button.pack(padx=20, pady=5)

        self.choice4_button = tk.Button(self.window, text=options[3],command=lambda: self.option_selected(options[3]))
        self.choice4_button.pack(padx=20, pady=5)

        self.next_button = tk.Button(self.window, text="Next Question",command=self.next_question)
        self.next_button.pack(padx=20, pady=10)
        
        self.feedback_label = tk.Label(self.window, text="", font=("Arial", 14))
        self.feedback_label.pack(padx=20, pady=10)
        
        self.correct_answer = quiz_data[self.current_index]["answer"]
        self.selected = False
    def option_selected(self, selected_option):
        if not self.selected:
            self.selected = True
           
            if selected_option == self.correct_answer:
                self.feedback_label.config(text="Correct!", fg="green")
                self.score.config(text=f"Score: {int(self.score.cget('text').split(': ')[1]) + 1}")
            else:
                self.score.config(text=f"Score: {int(self.score.cget('text').split(': ')[1]) - 1}")
                print(f"Selected: {selected_option}, Correct: {self.correct_answer}")
                self.feedback_label.config(text=f"Incorrect! The correct answer is: {self.correct_answer}", fg="red")
        
    def next_question(self):
        if self.current_index < len(quiz_data) - 1:
            self.current_index += 1
            next_q = quiz_data[self.current_index]["question"]
            next_opts = quiz_data[self.current_index]["options"]
            self.progress_label.config(text=f"Progress: {self.current_index + 1}/10")
            self.question_label.config(text=quiz_data[self.current_index]["question"])
            self.choice1_button.config(text=quiz_data[self.current_index]["options"][0],command=lambda: self.option_selected(next_opts[0]))
            self.choice2_button.config(text=quiz_data[self.current_index]["options"][1],command=lambda: self.option_selected(next_opts[1]))
            self.choice3_button.config(text=quiz_data[self.current_index]["options"][2],command=lambda: self.option_selected(next_opts[2]))
            self.choice4_button.config(text=quiz_data[self.current_index]["options"][3],command=lambda: self.option_selected(next_opts[3]))
            self.correct_answer = quiz_data[self.current_index]["answer"]
            print(f"Next Question: {next_q}, Options: {next_opts}, Correct Answer: {self.correct_answer}")

            self.feedback_label.config(text="")
            self.selected = False
        else:
            self.question_label.config(text="Quiz Completed!")
            self.choice1_button.pack_forget()
            self.choice2_button.pack_forget()
            self.choice3_button.pack_forget()
            self.choice4_button.pack_forget()
            self.next_button.pack_forget()



quiz_game = QuizGame()



# NEXT STEPS/ HOMEWORK:
# Move score and progress labels side by side 
# Space out next button and options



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