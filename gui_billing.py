import tkinter as tk
from tkinter import messagebox


def generate():
    try:
        p = float(entry_p.get())
        q = int(entry_q.get())
        total = p * q
        if total > 1000:
            total *= 0.9
        lbl_res.config(text=f"{total:.2f}")
    except ValueError:
        messagebox.showerror("Error", "Invalid input")


root = tk.Tk()
tk.Label(root, text="Price").pack()
entry_p = tk.Entry(root)
entry_p.pack()

tk.Label(root, text="Quantity").pack()
entry_q = tk.Entry(root)
entry_q.pack()

tk.Button(root, text="Generate Bill", command=generate).pack()

lbl_res = tk.Label(root, text="")
lbl_res.pack()
root.mainloop()
