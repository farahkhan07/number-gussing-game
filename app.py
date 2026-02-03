import tkinter as tk
import random

# Game setup
number = random.randint(1, 10)
attempts = 3

# Colors
BG_COLOR = "#ffffff"
BTN_COLOR = "#6c63ff"
ENTRY_COLOR = "#2d2d44"
TEXT_COLOR = "#ffffff"
WIN_COLOR = "#4CAF50"
LOSE_COLOR = "#FF5252"

def check_guess():
    global attempts

    try:
        guess = int(entry.get())
    except ValueError:
        result_label.config(text="⚠ Enter a number!", fg="#FFD166")
        return

    if guess == number:
        result_label.config(
            text="🎉 You got it right!",
            fg=WIN_COLOR
        )
        guess_button.config(state="disabled")
    else:
        attempts -= 1
        if attempts > 0:
            result_label.config(
                text=f"❌ Wrong! Attempts left: {attempts}",
                fg="#FF0B0B"
            )
        else:
            result_label.config(
                text=f"💀 Game Over! Number was {number}",
                fg=LOSE_COLOR
            )
            guess_button.config(state="disabled")

    entry.delete(0, tk.END)

# Window
root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("360x260")
root.config(bg=BG_COLOR)  

# Title
title_label = tk.Label(
    root,
    text="🎯 Guess the Number",
    font=("Segoe UI", 16, "bold"),
    bg=BG_COLOR,
    fg=TEXT_COLOR
)
title_label.pack(pady=15)

# Subtitle
subtitle = tk.Label(
    root,
    text="Pick a number between 1 and 10",
    font=("Segoe UI", 10),
    bg=BG_COLOR,
    fg="#000000"
)
subtitle.pack()

# Entry
entry = tk.Entry(
    root,
    font=("Segoe UI", 14),
    bg=ENTRY_COLOR,
    fg=TEXT_COLOR,
    insertbackground=TEXT_COLOR,
    relief="flat",
    justify="center",
    width=10
)
entry.pack(pady=15)

# Button
guess_button = tk.Button(
    root,
    text="GUESS",
    font=("Segoe UI", 11, "bold"),
    bg=BTN_COLOR,
    fg="white",
    activebackground="#554eea",
    activeforeground="white",
    relief="flat",
    padx=20,
    pady=5,
    command=check_guess
)
guess_button.pack()

# Result label
result_label = tk.Label(
    root,
    text="",
    font=("Segoe UI", 11),
    bg=BG_COLOR,
    fg=TEXT_COLOR
)
result_label.pack(pady=15)

root.mainloop()
