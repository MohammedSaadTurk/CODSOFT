import tkinter as tk
from tkinter import messagebox

DARK_BG = "#1a1a1a"
BORDER_COLOR = "#00d4ff"
TEXT_COLOR = "#ffffff"

def press(key):
    cur = entry.get()
    if key == "=":
        try:
            ans = eval(cur)
            entry.delete(0, tk.END)
            entry.insert(tk.END, str(ans))
        except:
            messagebox.showerror("Error", "Bad Math")
    elif key == "C":
        entry.delete(0, tk.END)
    else:
        entry.insert(tk.END, key)

root = tk.Tk()
root.title("Glass Calc")
root.geometry("350x500")

root.attributes('-alpha', 0.92) 
root.configure(bg=DARK_BG)

entry = tk.Entry(root, font=("Courier New", 30), bg=DARK_BG, fg=BORDER_COLOR, 
                 borderwidth=0, justify="right", insertbackground="white")
entry.pack(fill="x", pady=30, padx=20)

btn_frame = tk.Frame(root, bg=DARK_BG)
btn_frame.pack(expand=True, fill="both", padx=10, pady=10)

btns = [
    ['C', '/', '*', '-'],
    ['7', '8', '9', '+'],
    ['4', '5', '6', ' '], 
    ['1', '2', '3', '='],
    [' ', '0', '.', ' ']
]

for r, row in enumerate(btns):
    for c, char in enumerate(row):
        if char == ' ':
            continue
            
        btn = tk.Button(btn_frame, text=char, font=("Arial", 14, "bold"),
                        bg=DARK_BG, fg=TEXT_COLOR,
                        relief="flat", 
                        highlightbackground=BORDER_COLOR, 
                        highlightthickness=2,            
                        bd=0,                            
                        width=4, height=2,
                        command=lambda x=char: press(x))
        
        btn.grid(row=r, column=c, padx=8, pady=8, sticky="nsew")

for i in range(4):
    btn_frame.grid_columnconfigure(i, weight=1)
for i in range(5):
    btn_frame.grid_rowconfigure(i, weight=1)

root.mainloop()
