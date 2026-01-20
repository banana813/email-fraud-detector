import os
import tkinter as tk
from tkinter import ttk, messagebox
import joblib
import re
import sys

# cleaning the email text before running it through the model
def cleantext(text):
    text = text.lower()
    text = re.sub(r'\S+@\S+', '', text)
    text = re.sub(r'http\S+', '', text)
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

# loads the saved model file

if getattr(sys, "frozen", False):
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(__file__)

MODEL_PATH = os.path.join(BASE_DIR, "spam_model.joblib")

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError("Spam model joblib not found. Run training script first")

model = joblib.load(MODEL_PATH)

root = tk.Tk()
root.title("Email Fraud Detector")
root.geometry("800x600")
root.configure(bg="#0f0f0f")

# Set icon if you have one
if os.path.exists("logo.ico"):
    root.iconbitmap("logo.ico")

# color palette
dark_bg = "#0f0f0f"
dark_green = "#024d07"
primary_green = "#199621"
light_green = "#71ec7b"
text_white = "#ffffff"
grey = "#2b2b2b"

style = ttk.Style()
style.theme_use("clam")

# Set base styles
style.configure("TFrame", background=dark_bg)
style.configure("TLabel", background=dark_bg, foreground=text_white, font=("Calibri", 12))
style.configure("Title.TLabel", font=("Calibri", 20, "bold"), foreground=primary_green)
style.configure("Result.TLabel", font=("Calibri", 16, "bold"))

# Button style
style.configure("Green.TButton",
                font=("Calibri", 11, "bold"),
                padding=8,
                background=dark_green,
                foreground=text_white)

style.map("Green.TButton",
          background=[("active", primary_green), ("!active", dark_green)],
          foreground=[("active", text_white), ("!active", text_white)])

banner = ttk.Frame(root)
banner.pack(fill="x", padx=20, pady=20)

title = ttk.Label(banner, text="Email Fraud Detector", style="Title.TLabel")
title.pack(side="left")

input_frame = ttk.Frame(root)
input_frame.pack(fill="both", expand=True, padx=20)

input_label = ttk.Label(input_frame, text="Paste the email below:")
input_label.pack(anchor="w", pady=(0, 10))

email_textbox = tk.Text(input_frame, height=18, bg=grey, fg=text_white, insertbackground=text_white, font=("Calibri", 11))
email_textbox.pack(fill="both", expand=True)

result_frame = ttk.Frame(root)
result_frame.pack(fill="x", padx=20, pady=20)

result_label = ttk.Label(result_frame, text="Result: ", style="Result.TLabel")
result_label.pack(side="left")

prob_label = ttk.Label(result_frame, text="Probability: 0%", style="Result.TLabel")
prob_label.pack(side="right")

button_frame = ttk.Frame(root)
button_frame.pack(fill="x", padx=20, pady=10)

check_button = ttk.Button(button_frame, text="Check Email", style="Green.TButton")
check_button.pack(side="left", padx=(0, 10))

clear_button = ttk.Button(button_frame, text="Clear", style="Green.TButton")
clear_button.pack(side="left", padx=(0, 10))

quit_button = ttk.Button(button_frame, text="Quit", style="Green.TButton", command=root.quit)
quit_button.pack(side="right")

def check_email():
    if model is None:
        return

    raw_text = email_textbox.get("1.0", tk.END).strip()
    if not raw_text:
        messagebox.showwarning("Empty Email", "Please paste an email to check.")
        return

    cleaned = cleantext(raw_text)
    probability = model.predict_proba([cleaned])[0][1]

    if probability > 0.6:
        result_label.config(text="Result: FRAUD", foreground="#ff4c4c")
    else:
        result_label.config(text="Result: VALID", foreground=light_green)

    prob_label.config(text=f"Probability: {probability:.2f}")

check_button.config(command=check_email)

def clear_email():
    email_textbox.delete("1.0", tk.END)
    result_label.config(text="Result: ", foreground=text_white)
    prob_label.config(text="Probability: 0%")

clear_button.config(command=clear_email)

root.mainloop()
