import tkinter as tk
import random


window = tk.Tk()
window.title("Rock Paper Scissors")
window.geometry("500x550")
window.config(bg="lightblue")

choices = ["Rock", "Paper", "Scissors"]

player_choice = ""
computer_choice = ""

def play_game(player):
    global player_choice, computer_choice

    player_choice = player
    computer_choice = random.choice(choices)

    player_label.config(text="You chose: " + player_choice)
    computer_label.config(text="Computer chose: " + computer_choice)

    # Check the winner
    if player_choice == computer_choice:
        result_label.config(text="It's a Tie!yeeeh!!!")

    elif (
        (player_choice == "Rock" and computer_choice == "Scissors")
        or
        (player_choice == "Paper" and computer_choice == "Rock")
        or
        (player_choice == "Scissors" and computer_choice == "Paper")
    ):
        result_label.config(text="You Win! 🎉 hurray!!!")

    else:
        result_label.config(text="Computer Wins! 🤖 yeeeh!!!")



def reset_game():
    player_label.config(text="You chose: ")
    computer_label.config(text="Computer chose: ")
    result_label.config(text="Choose Rock, Paper or Scissors!")


title_label = tk.Label(
    window,
    text="ROCK PAPER SCISSORS",
    font=("Arial", 22, "bold"),
    bg="blue"
)

title_label.pack(pady=25)


instruction_label = tk.Label(
    window,
    text="Choose your move:",
    font=("Arial", 15),
    bg="Grey"
)

instruction_label.pack(pady=10)

rock_button = tk.Button(
    window,
    text="🪨 Rock",
    font=("Arial", 14, "bold"),
    width=15,
    command=lambda: play_game("Rock")
)

rock_button.pack(pady=8)


paper_button = tk.Button(
    window,
    text="📄 Paper",
    font=("Arial", 14, "bold"),
    width=15,
    command=lambda: play_game("Paper")
)

paper_button.pack(pady=8)


scissors_button = tk.Button(
    window,
    text="✂️ Scissors",
    font=("Arial", 14, "bold"),
    width=15,
    command=lambda: play_game("Scissors")
)

scissors_button.pack(pady=8)

player_label = tk.Label(
    window,
    text="You chose: ",
    font=("Arial", 14),
    bg="lightblue"
)

player_label.pack(pady=15)


computer_label = tk.Label(
    window,
    text="Computer chose: ",
    font=("Arial", 14),
    bg="lightblue"
)

computer_label.pack(pady=5)


result_label = tk.Label(
    window,
    text="Choose Rock, Paper or Scissors!",
    font=("Arial", 16, "bold"),
    bg="lightblue"
)

result_label.pack(pady=25)

reset_button = tk.Button(
    window,
    text="Reset Game",
    font=("Arial", 12, "bold"),
    width=15,
    command=reset_game
)

reset_button.pack(pady=10)

window.mainloop()