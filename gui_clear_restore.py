import tkinter as tk


def clear_label():
    label.config(text="")
    btn_clear.config(state=tk.DISABLED)
    btn_restore.config(state=tk.NORMAL)


def restore_label():
    label.config(text="Python GUI Demo")
    btn_restore.config(state=tk.DISABLED)
    btn_clear.config(state=tk.NORMAL)


root = tk.Tk()
label = tk.Label(root, text="Python GUI Demo")
label.pack()

btn_clear = tk.Button(root, text="Clear", command=clear_label)
btn_clear.pack()

btn_restore = tk.Button(root, text="Restore", command=restore_label, state=tk.DISABLED)
btn_restore.pack()

root.mainloop()
