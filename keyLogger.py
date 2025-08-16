import tkinter as tk
from datetime import datetime

# File to store logs
LOG_FILE = "key_log.txt"

def log_key(event):
    key = event.char if event.char else f"[{event.keysym}]"
    with open(LOG_FILE, "a") as f:
        f.write(f"{datetime.now()} - {key}\n")

# GUI setup
root = tk.Tk()
root.title("Safe Keylogger Demo")
root.geometry("400x200")

label = tk.Label(root, text="Type here (this will be logged):", font=("Arial", 12))
label.pack(pady=10)

text_box = tk.Text(root, width=40, height=5, font=("Arial", 12))
text_box.pack()
text_box.bind("<Key>", log_key)

root.mainloop()
