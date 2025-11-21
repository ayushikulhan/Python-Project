import tkinter as tk
import random
import time

test = [
    "A paragraph is a self-contained unit of discourse in writing dealing with a particular point or idea.",
    "My name is Ayushi Kulhan",
    "Welcome to AK online typing studio"
]

def start_test():
    global start_time, sample_text
    sample_text = random.choice(test)
    text_label.config(text=sample_text)
    typing_area.delete("1.0", tk.END)   # clear typing box
    start_time = time.time()

def check_result():
    end_time = time.time()
    user_input = typing_area.get("1.0", tk.END).strip()  # get all text
    speed = round(len(user_input) / (end_time - start_time), 2)
    errors = sum(1 for i, c in enumerate(sample_text) if i >= len(user_input) or user_input[i] != c)
    result_label.config(text=f"Speed: {speed} chars/sec | Errors: {errors}")

root = tk.Tk()
root.title("Typing Speed Test")
root.geometry("800x600")   # bigger window

# Display text to type
text_label = tk.Label(root, text="Click Start to begin", wraplength=700, font=("Arial", 14))
text_label.pack(pady=20)

# Large typing area
typing_area = tk.Text(root, width=80, height=15, font=("Arial", 14))
typing_area.pack(pady=20)

# Buttons
start_button = tk.Button(root, text="Start", command=start_test, font=("Arial", 12))
start_button.pack(pady=10)

check_button = tk.Button(root, text="Check", command=check_result, font=("Arial", 12))
check_button.pack(pady=10)

# Result display
result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack(pady=20)

# Escape key to exit fullscreen if needed
root.bind("<Escape>", lambda e: root.destroy())

root.mainloop()
