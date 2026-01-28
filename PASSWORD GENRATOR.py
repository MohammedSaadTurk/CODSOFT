import tkinter as tk
from tkinter import messagebox
import random
import string

DARK_BROWN = "#3e2723"
LIGHT_BROWN = "#d7ccc8"
WOOD_BROWN = "#a1887f"
HOVER_BROWN = "#8d6e63"

def on_enter(e):
    btn.config(bg=HOVER_BROWN)

def on_leave(e):
    btn.config(bg=WOOD_BROWN)

def make_pass():
    val = input_box.get()
    if not val.isdigit():
        messagebox.showerror("Error", "Enter a number!")
        return
    
    length = int(val)
    pool = string.ascii_lowercase + string.ascii_uppercase + string.digits + "!@#$%^&*()"
    password = "".join(random.choice(pool) for _ in range(length))
    
    output_box.config(state="normal")
    output_box.delete(0, tk.END)
    output_box.insert(0, password)
    output_box.config(state="readonly")

root = tk.Tk()
root.title("Vintage PassGen")
root.geometry("400x420")
root.config(bg=LIGHT_BROWN)

title = tk.Label(root, text="Password Generator", font=("Verdana", 16, "bold"), 
                 bg=LIGHT_BROWN, fg=DARK_BROWN)
title.pack(pady=25)

label1 = tk.Label(root, text="Number of Characters:", bg=LIGHT_BROWN, 
                 fg=DARK_BROWN, font=("Verdana", 10))
label1.pack()

input_box = tk.Entry(root, font=("Arial", 12), width=8, bg="white", 
                     fg=DARK_BROWN, relief="solid", borderwidth=1, justify="center")
input_box.pack(pady=10)
input_box.insert(0, "12")

btn = tk.Button(root, text="GENERATE", command=make_pass, 
                bg=WOOD_BROWN, fg="white", font=("Verdana", 11, "bold"),
                relief="flat", width=15, height=2, cursor="hand2")
btn.pack(pady=20)

btn.bind("<Enter>", on_enter)
btn.bind("<Leave>", on_leave)

output_box = tk.Entry(root, font=("Courier New", 14, "bold"), width=22, 
                      bg=LIGHT_BROWN, fg=DARK_BROWN, justify="center", 
                      state="readonly", borderwidth=0)
output_box.pack(pady=20)

root.mainloop()
