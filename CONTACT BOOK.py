import tkinter as tk
from tkinter import messagebox
import json
import os

DARK_BROWN = "#3e2723"
LIGHT_BROWN = "#d7ccc8"
WOOD_BROWN = "#a1887f"
HOVER_BROWN = "#8d6e63"

contacts = []

def on_enter(e):
    e.widget.config(bg=HOVER_BROWN)

def on_leave(e):
    e.widget.config(bg=WOOD_BROWN)

def save_to_file():
    try:
        with open("contacts_data.json", "w") as f:
            json.dump(contacts, f)
    except Exception as e:
        messagebox.showerror("Error", f"Could not save: {e}")

def load_from_file():
    global contacts
    if os.path.exists("contacts_data.json"):
        try:
            with open("contacts_data.json", "r") as f:
                data = f.read()
                contacts = json.loads(data) if data else []
            update_list()
        except:
            contacts = []

def add_contact():
    name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()
    addr = addr_entry.get().strip()
    
    if name and phone:
        contacts.append({"name": name, "phone": phone, "email": email, "address": addr})
        save_to_file()
        update_list()
        clear_entries()
        messagebox.showinfo("Success", "Information Submitted!")
    else:
        messagebox.showwarning("Input Error", "Name and Phone are required!")

def update_list():
    listbox.delete(0, tk.END)
    for c in contacts:
        listbox.insert(tk.END, f"{c['name']} - {c['phone']}")

def search_contact():
    query = search_entry.get().lower().strip()
    listbox.delete(0, tk.END)
    for c in contacts:
        if query in c['name'].lower() or query in c['phone']:
            listbox.insert(tk.END, f"{c['name']} - {c['phone']}")

def delete_contact():
    selection = listbox.curselection()
    if selection:
        idx = selection[0]
        val = listbox.get(idx)
        for i, c in enumerate(contacts):
            if f"{c['name']} - {c['phone']}" == val:
                contacts.pop(i)
                break
        save_to_file()
        update_list()
    else:
        messagebox.showerror("Error", "Select a contact first")

def clear_entries():
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    addr_entry.delete(0, tk.END)

root = tk.Tk()
root.title("IT Contact Manager")
root.geometry("450x620")
root.configure(bg=LIGHT_BROWN)

frame = tk.Frame(root, bg=LIGHT_BROWN, padx=20, pady=20)
frame.pack(expand=True)

tk.Label(frame, text="Contact Book", font=("Verdana", 18, "bold"), bg=LIGHT_BROWN, fg=DARK_BROWN).grid(row=0, columnspan=2, pady=20)

tk.Label(frame, text="Name:", bg=LIGHT_BROWN, fg=DARK_BROWN, font=("Arial", 10, "bold")).grid(row=1, column=0, sticky="e", pady=5)
name_entry = tk.Entry(frame, width=25, relief="solid")
name_entry.grid(row=1, column=1, pady=5)

tk.Label(frame, text="Phone:", bg=LIGHT_BROWN, fg=DARK_BROWN, font=("Arial", 10, "bold")).grid(row=2, column=0, sticky="e", pady=5)
phone_entry = tk.Entry(frame, width=25, relief="solid")
phone_entry.grid(row=2, column=1, pady=5)

tk.Label(frame, text="Email:", bg=LIGHT_BROWN, fg=DARK_BROWN, font=("Arial", 10, "bold")).grid(row=3, column=0, sticky="e", pady=5)
email_entry = tk.Entry(frame, width=25, relief="solid")
email_entry.grid(row=3, column=1, pady=5)

tk.Label(frame, text="Address:", bg=LIGHT_BROWN, fg=DARK_BROWN, font=("Arial", 10, "bold")).grid(row=4, column=0, sticky="e", pady=5)
addr_entry = tk.Entry(frame, width=25, relief="solid")
addr_entry.grid(row=4, column=1, pady=5)

btn_submit = tk.Button(frame, text="SUBMIT", command=add_contact, bg=WOOD_BROWN, fg="white", font=("Arial", 10, "bold"), width=20, relief="flat")
btn_submit.grid(row=5, columnspan=2, pady=20)
btn_submit.bind("<Enter>", on_enter)
btn_submit.bind("<Leave>", on_leave)

search_entry = tk.Entry(frame, width=20, relief="solid")
search_entry.grid(row=6, column=0, pady=5, padx=5)
btn_search = tk.Button(frame, text="Search", command=search_contact, bg=DARK_BROWN, fg="white", width=10)
btn_search.grid(row=6, column=1, pady=5)

listbox = tk.Listbox(frame, width=45, height=10, relief="solid")
listbox.grid(row=7, columnspan=2, pady=10)

btn_del = tk.Button(frame, text="DELETE SELECTED", command=delete_contact, bg="#c0392b", fg="white", font=("Arial", 9, "bold"), width=20)
btn_del.grid(row=8, columnspan=2, pady=10)

load_from_file()
root.mainloop()
