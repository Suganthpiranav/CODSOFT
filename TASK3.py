from tkinter import *
from tkinter import messagebox

contacts = []

# -------------------- Functions --------------------

def add_contact():
    name = name_entry.get()
    phone = phone_entry.get()
    email = email_entry.get()
    address = address_entry.get()

    if name == "" or phone == "":
        messagebox.showwarning("Warning", "Name and Phone are required!")
        return

    contacts.append({
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    })

    refresh_list()
    clear_fields()
    messagebox.showinfo("Success", "Contact Added Successfully!")

def refresh_list():
    listbox.delete(0, END)
    for contact in contacts:
        listbox.insert(END, f"{contact['name']} - {contact['phone']}")

def clear_fields():
    name_entry.delete(0, END)
    phone_entry.delete(0, END)
    email_entry.delete(0, END)
    address_entry.delete(0, END)

def select_contact(event):
    try:
        index = listbox.curselection()[0]
        contact = contacts[index]

        clear_fields()

        name_entry.insert(0, contact["name"])
        phone_entry.insert(0, contact["phone"])
        email_entry.insert(0, contact["email"])
        address_entry.insert(0, contact["address"])
    except:
        pass

def update_contact():
    try:
        index = listbox.curselection()[0]

        contacts[index] = {
            "name": name_entry.get(),
            "phone": phone_entry.get(),
            "email": email_entry.get(),
            "address": address_entry.get()
        }

        refresh_list()
        clear_fields()
        messagebox.showinfo("Success", "Contact Updated!")

    except:
        messagebox.showwarning("Warning", "Select a contact first!")

def delete_contact():
    try:
        index = listbox.curselection()[0]
        contacts.pop(index)
        refresh_list()
        clear_fields()
        messagebox.showinfo("Success", "Contact Deleted!")

    except:
        messagebox.showwarning("Warning", "Select a contact first!")

def search_contact():
    keyword = search_entry.get().lower()

    listbox.delete(0, END)

    for contact in contacts:
        if keyword in contact["name"].lower() or keyword in contact["phone"]:
            listbox.insert(END, f"{contact['name']} - {contact['phone']}")

# -------------------- GUI --------------------

root = Tk()
root.title("Contact Book")
root.geometry("600x650")
root.configure(bg="lightblue")

Label(root, text="CONTACT BOOK",
      font=("Arial", 20, "bold"),
      bg="lightblue").pack(pady=10)

Label(root, text="Name", bg="lightblue").pack()
name_entry = Entry(root, width=40)
name_entry.pack()

Label(root, text="Phone", bg="lightblue").pack()
phone_entry = Entry(root, width=40)
phone_entry.pack()

Label(root, text="Email", bg="lightblue").pack()
email_entry = Entry(root, width=40)
email_entry.pack()

Label(root, text="Address", bg="lightblue").pack()
address_entry = Entry(root, width=40)
address_entry.pack(pady=5)

Button(root, text="Add Contact",
       command=add_contact,
       bg="green", fg="white", width=20).pack(pady=3)

Button(root, text="Update Contact",
       command=update_contact,
       bg="orange", fg="white", width=20).pack(pady=3)

Button(root, text="Delete Contact",
       command=delete_contact,
       bg="red", fg="white", width=20).pack(pady=3)

Label(root, text="Search (Name/Phone)",
      bg="lightblue").pack(pady=5)

search_entry = Entry(root, width=30)
search_entry.pack()

Button(root, text="Search",
       command=search_contact,
       bg="blue", fg="white", width=20).pack(pady=5)

listbox = Listbox(root, width=60, height=15)
listbox.pack(pady=10)

listbox.bind("<<ListboxSelect>>", select_contact)

root.mainloop()