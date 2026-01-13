import random
import tkinter as tk


def play(player_choice):
    choices = {
        "rock": "✊",
        "paper": "✋",
        "scissors": "✌"
    }

    computer_choice = random.choice(list(choices.keys()))

    if player_choice == computer_choice:
        result = "It's a Tie!"
    elif (
        (player_choice == "rock" and computer_choice == "scissors") or
        (player_choice == "paper" and computer_choice == "rock") or
        (player_choice == "scissors" and computer_choice == "paper")
    ):
        result = "You Win!"
    else:
        result = "You Lose!"

    result_label.config(
        text=f"YOU {choices[player_choice]}   vs   {choices[computer_choice]} COMPUTER\n\n{result}"
    )

# Window setup
window = tk.Tk()
window.title("Rock Paper Scissors")
window.geometry("420x320")
window.resizable(False, False)

title = tk.Label(
    window,
    text="Rock Paper Scissors",
    font=("Arial", 20, "bold")
)
title.pack(pady=10)

button_frame = tk.Frame(window)
button_frame.pack(pady=20)

# Hand buttons
tk.Button(
    button_frame,
    text="✊\nRock",
    font=("Arial", 16),
    width=8,
    height=3,
    command=lambda: play("rock")
).grid(row=0, column=0, padx=5)

tk.Button(
    button_frame,
    text="✋\nPaper",
    font=("Arial", 16),
    width=8,
    height=3,
    command=lambda: play("paper")
).grid(row=0, column=1, padx=5)

tk.Button(
    button_frame,
    text="✌\nScissors",
    font=("Arial", 16),
    width=8,
    height=3,
    command=lambda: play("scissors")
).grid(row=0, column=2, padx=5)

result_label = tk.Label(
    window,
    text="Choose your hand",
    font=("Arial", 14),
    justify="center"
)
result_label.pack(pady=20)

window.mainloop()
