import tkinter as tk
from tkinter import messagebox
import json
import os

FILE_NAME = "contacts.json"


def load_contacts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}

def save_contacts():
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)



def add_contact():
    name = entry_name.get().strip()
    phone = entry_phone.get().strip()
    email = entry_email.get().strip()

    if not name:
        messagebox.showerror("Error", "Name is required")
        return

    if name in contacts:
        messagebox.showerror("Error", "Contact already exists")
        return

    contacts[name] = {"phone": phone, "email": email}
    save_contacts()
    refresh_list()
    clear_fields()
    messagebox.showinfo("Success", "Contact added")

def update_contact():
    selected = listbox.get(tk.ACTIVE)
    if not selected:
        messagebox.showerror("Error", "Select a contact to edit")
        return

    name = entry_name.get().strip()
    phone = entry_phone.get().strip()
    email = entry_email.get().strip()

    if not name:
        messagebox.showerror("Error", "Name cannot be empty")
        return

    
    if name != selected:
        contacts[name] = contacts.pop(selected)

    contacts[name]["phone"] = phone
    contacts[name]["email"] = email

    save_contacts()
    refresh_list()
    messagebox.showinfo("Success", "Contact updated")

def delete_contact():
    selected = listbox.get(tk.ACTIVE)
    if not selected:
        messagebox.showerror("Error", "Select a contact to delete")
        return

    confirm = messagebox.askyesno("Confirm", "Delete contact permanently?")
    if confirm:
        del contacts[selected]
        save_contacts()
        refresh_list()
        clear_fields()
        messagebox.showinfo("Deleted", "Contact removed permanently")

def load_selected_contact(event):
    selected = listbox.get(tk.ACTIVE)
    if selected:
        entry_name.delete(0, tk.END)
        entry_phone.delete(0, tk.END)
        entry_email.delete(0, tk.END)

        entry_name.insert(0, selected)
        entry_phone.insert(0, contacts[selected]["phone"])
        entry_email.insert(0, contacts[selected]["email"])

def refresh_list():
    listbox.delete(0, tk.END)
    for name in sorted(contacts.keys()):
        listbox.insert(tk.END, name)

def clear_fields():
    entry_name.delete(0, tk.END)
    entry_phone.delete(0, tk.END)
    entry_email.delete(0, tk.END)



contacts = load_contacts()

app = tk.Tk()
app.title("Contact Management System")
app.geometry("400x450")

tk.Label(app, text="Name").pack()
entry_name = tk.Entry(app)
entry_name.pack(fill=tk.X, padx=10)

tk.Label(app, text="Phone").pack()
entry_phone = tk.Entry(app)
entry_phone.pack(fill=tk.X, padx=10)

tk.Label(app, text="Email").pack()
entry_email = tk.Entry(app)
entry_email.pack(fill=tk.X, padx=10)

tk.Button(app, text="Add Contact", command=add_contact).pack(pady=5)
tk.Button(app, text="Update Contact", command=update_contact).pack(pady=5)
tk.Button(app, text="Delete Contact", command=delete_contact).pack(pady=5)

tk.Label(app, text="Contacts").pack(pady=10)

listbox = tk.Listbox(app)
listbox.pack(fill=tk.BOTH, expand=True, padx=10)
listbox.bind("<<ListboxSelect>>", load_selected_contact)

refresh_list()

app.mainloop()
