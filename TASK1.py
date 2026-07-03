from tkinter import *
from tkinter import messagebox

# Main Window
root = Tk()
root.title("To-Do List")
root.geometry("500x500")
root.config(bg="lightblue")

tasks = []

# Functions
def add_task():
    task = task_entry.get()
    if task != "":
        tasks.append(task)
        listbox.insert(END, task)
        task_entry.delete(0, END)
    else:
        messagebox.showwarning("Warning", "Please enter a task.")

def delete_task():
    try:
        selected = listbox.curselection()[0]
        listbox.delete(selected)
        tasks.pop(selected)
    except:
        messagebox.showwarning("Warning", "Please select a task.")

def update_task():
    try:
        selected = listbox.curselection()[0]
        new_task = task_entry.get()

        if new_task != "":
            tasks[selected] = new_task
            listbox.delete(selected)
            listbox.insert(selected, new_task)
            task_entry.delete(0, END)
        else:
            messagebox.showwarning("Warning", "Enter updated task.")
    except:
        messagebox.showwarning("Warning", "Please select a task.")

def mark_completed():
    try:
        selected = listbox.curselection()[0]
        task = listbox.get(selected)

        if not task.startswith("✔ "):
            listbox.delete(selected)
            listbox.insert(selected, "✔ " + task)
    except:
        messagebox.showwarning("Warning", "Please select a task.")

# Heading
title = Label(root, text="TO-DO LIST", font=("Arial", 20, "bold"),
              bg="lightblue")
title.pack(pady=10)

# Entry Box
task_entry = Entry(root, width=40, font=("Arial", 14))
task_entry.pack(pady=10)

# Buttons
Button(root, text="Add Task", width=15, command=add_task,
       bg="green", fg="white").pack(pady=5)

Button(root, text="Update Task", width=15, command=update_task,
       bg="orange", fg="white").pack(pady=5)

Button(root, text="Delete Task", width=15, command=delete_task,
       bg="red", fg="white").pack(pady=5)

Button(root, text="Mark Completed", width=15, command=mark_completed,
       bg="blue", fg="white").pack(pady=5)

# Listbox
listbox = Listbox(root, width=45, height=12, font=("Arial", 12))
listbox.pack(pady=15)

# Run Application
root.mainloop()