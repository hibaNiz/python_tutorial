import tkinter as tk


def check():
    p = entry_p.get()
    l = len(p) >= 8
    d = any(c.isdigit() for c in p)
    s = any(not c.isalnum() for c in p)
    if l and d and s:
        lbl_res.config(text="Strong")
    elif l and (d or s):
        lbl_res.config(text="Moderate")
    else:
        lbl_res.config(text="Weak")


root = tk.Tk()
entry_p = tk.Entry(root, show="*")
entry_p.pack()

tk.Button(root, text="Check Strength", command=check).pack()

lbl_res = tk.Label(root, text="")
lbl_res.pack()
root.mainloop()
