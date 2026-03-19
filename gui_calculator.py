import tkinter as tk
from tkinter import messagebox


def calculate(op):
    try:
        a = int(entry_a.get())
        b = int(entry_b.get())
        if op == "+":
            res = a + b
        elif op == "-":
            res = a - b
        elif op == "*":
            res = a * b
        elif op == "/":
            res = a / b
        lbl_res.config(text=str(res))
    except ZeroDivisionError:
        messagebox.showerror("Error", "Division by zero")
    except ValueError:
        messagebox.showerror("Error", "Invalid integer")


root = tk.Tk()
entry_a = tk.Entry(root)
entry_a.pack()
entry_b = tk.Entry(root)
entry_b.pack()

tk.Button(root, text="Add", command=lambda: calculate("+")).pack()
tk.Button(root, text="Subtract", command=lambda: calculate("-")).pack()
tk.Button(root, text="Multiply", command=lambda: calculate("*")).pack()
tk.Button(root, text="Divide", command=lambda: calculate("/")).pack()

lbl_res = tk.Label(root, text="")
lbl_res.pack()
root.mainloop()
