import tkinter as tk
from tkinter import *


root = tk.Tk()
root.title("Advanced Virtual Keyboard")
root.geometry("1000x700")
root.resizable(False, False)

dark_mode = False

def apply_theme():
    bg = "#1e1e1e" if dark_mode else "#f0f0f0"
    fg = "#ffffff" if dark_mode else "#000000"
    btn_bg = "#3c3f41" if dark_mode else "#c3b5c5"

    root.config(bg=bg)
    text_area.config(bg="#2d2d2d" if dark_mode else "white",
                     fg="white" if dark_mode else "black",
                     insertbackground="white" if dark_mode else "black")

    for btn in all_buttons:
        btn.config(bg=btn_bg, fg=fg)


def toggle_dark_mode():
    global dark_mode
    dark_mode = not dark_mode
    apply_theme()



text_area = tk.Text(root, font=("Arial", 16), height=6, width=50)
text_area.grid(row=0, column=0, columnspan=15, padx=10, pady=10)



shift_on = False
caps_on = False

shift_symbols = {
    "1": "!", "2": "@", "3": "#", "4": "$",
    "5": "%", "6": "^", "7": "&", "8": "*"
}




def on_key_press(value):
    global shift_on, caps_on

    if value == "Space":
        text_area.insert(tk.END, " ")

    elif value == "Enter":
        text_area.insert(tk.END, "\n")

    elif value == "Backspace":
        text_area.delete("end-2c", "end-1c")

    elif value == "Clear":
        text_area.delete("1.0", tk.END)

    elif value == "Copy":
        root.copy(text_area.get("1.0", tk.END))

    elif value == "Paste":
        text_area.insert(tk.END, tk.paste())

    elif value == "Shift":
        shift_on = True

    elif value == "Caps":
        caps_on = not caps_on

    else:
       
        if shift_on and value in shift_symbols:
            text_area.insert(tk.END, shift_symbols[value])

        else:
            if caps_on or shift_on:
                text_area.insert(tk.END, value.upper())
            else:
                text_area.insert(tk.END, value.lower())

        shift_on = False  



keys = [
    ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "Backspace"],
    ["q", "w", "e", "r", "t", "y", "u", "i", "o", "p", "{", "}"],
    ["a", "s", "d", "f", "g", "h", "j", "k", "l", ";", "'", "Enter"],
    ["Shift", "z", "x", "c", "v", "b", "n", "m", ",", ".", "Space"],
]

control_keys = ["Caps", "Copy", "Paste", "Clear", "Dark Mode"]

all_buttons = []


for i, row in enumerate(keys):
    for j, key in enumerate(row):
        btn = tk.Button(
            root, text=key, width=6, height=2,
            font=("Arial", 12, "bold"),
            bg="#c3b5c5",
            fg="black",
            relief="raised",
            bd=3,
            command=lambda val=key: on_key_press(val)
        )
        btn.grid(row=i+1, column=j, padx=4, pady=4)
        all_buttons.append(btn)


for i, key in enumerate(control_keys):
    btn = tk.Button(
        root, text=key, width=10, height=2,
        font=("Arial", 12, "bold"),
        bg="#c3b5c5",
        fg="black",
        relief="raised",
        bd=3,
        command=(toggle_dark_mode if key == "Dark Mode"
                 else lambda val=key: on_key_press(val))
    )
    btn.grid(row=6, column=i, padx=4, pady=10)
    all_buttons.append(btn)

apply_theme()
root.mainloop()
