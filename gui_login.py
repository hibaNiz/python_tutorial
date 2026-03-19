import tkinter as tk
from tkinter import messagebox


def login():
    u = entry_u.get()
    p = entry_p.get()
    if not u or not p:
        messagebox.showwarning("Error", "Fields cannot be empty")
    elif u == "admin" and p == "admin":
        messagebox.showinfo("Success", "Login Successful")
    else:
        messagebox.showerror("Error", "Invalid credentials")


root = tk.Tk()
tk.Label(root, text="Username").pack()
entry_u = tk.Entry(root)
entry_u.pack()

tk.Label(root, text="Password").pack()
entry_p = tk.Entry(root, show="*")
entry_p.pack()

tk.Button(root, text="Login", command=login).pack()

root.mainloop()
