from tkinter import *
from tkinter import messagebox

# Function to perform calculation
def calculate():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        operation = operation_var.get()

        if operation == "Addition":
            result = num1 + num2
        elif operation == "Subtraction":
            result = num1 - num2
        elif operation == "Multiplication":
            result = num1 * num2
        elif operation == "Division":
            if num2 == 0:
                messagebox.showerror("Error", "Division by zero is not allowed!")
                return
            result = num1 / num2
        else:
            messagebox.showwarning("Warning", "Please select an operation.")
            return

        result_label.config(text=f"Result: {result}")

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers.")

# Main Window
root = Tk()
root.title("Simple Calculator")
root.geometry("400x350")
root.configure(bg="lightblue")

# Heading
Label(root, text="Simple Calculator",
      font=("Arial", 18, "bold"),
      bg="lightblue").pack(pady=10)

# Number 1
Label(root, text="Enter First Number:",
      bg="lightblue", font=("Arial", 12)).pack()
entry1 = Entry(root, font=("Arial", 12))
entry1.pack(pady=5)

# Number 2
Label(root, text="Enter Second Number:",
      bg="lightblue", font=("Arial", 12)).pack()
entry2 = Entry(root, font=("Arial", 12))
entry2.pack(pady=5)

# Operation Dropdown
Label(root, text="Select Operation:",
      bg="lightblue", font=("Arial", 12)).pack()

operation_var = StringVar()
operation_var.set("Addition")

operations = OptionMenu(root, operation_var,
                        "Addition",
                        "Subtraction",
                        "Multiplication",
                        "Division")
operations.pack(pady=5)

# Calculate Button
Button(root,
       text="Calculate",
       command=calculate,
       bg="green",
       fg="white",
       font=("Arial", 12),
       width=15).pack(pady=15)

# Result Label
result_label = Label(root,
                     text="Result:",
                     bg="lightblue",
                     font=("Arial", 14, "bold"))
result_label.pack(pady=10)

# Run Application
root.mainloop()