import tkinter as tk
from tkinter import messagebox


def convert():
    try:
        c = float(entry_c.get())
        f = (c * 9 / 5) + 32
        entry_f.config(state=tk.NORMAL)
        entry_f.delete(0, tk.END)
        entry_f.insert(0, f"{f:.2f}")
        entry_f.config(state="readonly")
    except ValueError:
        messagebox.showerror("Error", "Invalid input")


root = tk.Tk()
tk.Label(root, text="Celsius").pack()
entry_c = tk.Entry(root)
entry_c.pack()

tk.Button(root, text="Convert to Fahrenheit", command=convert).pack()

tk.Label(root, text="Fahrenheit").pack()
entry_f = tk.Entry(root, state="readonly")
entry_f.pack()

root.mainloop()
