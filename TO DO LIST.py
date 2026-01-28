import tkinter as tk
from tkinter import messagebox

win = tk.Tk()
win.title("My Study To-Do List")
win.geometry("350x520")
win.config(bg='#2c3e50')

def addTask():
    item = entry1.get()
    if item == "":
        messagebox.showwarning("Empty!", "You gotta type something first")
    else:
        list_box.insert(tk.END, item)
        entry1.delete(0, tk.END)

def removeTask():
    try:
        selected = list_box.curselection()
        list_box.delete(selected)
    except:
        messagebox.showerror("Error", "Click on a task to delete it!")

def saveList():
    try:
        tasks = list_box.get(0, tk.END)
        with open("tasks.txt", "w") as f:
            for t in tasks:
                f.write(t + "\n")
        messagebox.showinfo("Saved", "List saved to tasks.txt!")
    except Exception as e:
        messagebox.showerror("Error", f"Could not save: {e}")

label = tk.Label(win, text="My Tasks For Today", bg='#2c3e50', fg='white', font=('Verdana', 15))
label.pack(pady=15)

entry1 = tk.Entry(win, width=25, font=('Arial', 12))
entry1.pack(pady=5)

add_btn = tk.Button(win, text="Add to list", command=addTask, bg='#27ae60', fg='white', width=15)
add_btn.pack(pady=10)

list_box = tk.Listbox(win, width=30, height=8, font=('Arial', 12), bg='#ecf0f1', selectbackground='#f1c40f')
list_box.pack(pady=5)

del_btn = tk.Button(win, text="Delete Task", command=removeTask, bg='#c0392b', fg='white', width=15)
del_btn.pack(pady=10)

save_btn = tk.Button(win, text="Save List", command=saveList, bg='#3498db', fg='white', width=15)
save_btn.pack(pady=10)

win.mainloop()
