import tkinter as tk
from tkmacosx import Button

root = tk.Tk()
root.title("111")
root.geometry("600x400")

def create_input(width, padding, text, parent=root):
    entry = tk.Entry(parent, width=width, fg="gray", bd=3, relief="ridge", highlightthickness=1)
    entry.pack(pady=padding, anchor="center")
    entry.bind("<FocusIn>", lambda e: entry.delete(0, "end") if entry.get() == text else None)
    entry.bind("<FocusOut>", lambda e: entry.insert(0, text) if not entry.get() else None)
    entry.insert(0, text)
    entry.get()

    return entry

def create_button(command, text, parent=root, padding=10, width=120, height=20, side="top", anchor=None, x=None, y=None):
    button = Button(
       parent,
       text=text, 
       command=command, 
       bg="#55D8CD",
       fg="#0A2540", 
       activebackground="#9FE9E3", 
       overbackground="#7AE1D8", 
       font=("Courier New", 14, "normal"), 
       width=width, 
       height=height
       )
    if x is not None and y is not None:
        button.place(x=x, y=y)
    else:
        button.pack(pady=padding, padx=5, side=side, anchor=anchor)

def create_text(text, padding, parent=root):
    label = tk.Label(parent, text=text, wraplength=500)
    label.pack(pady=padding)
    return label

def clear_screen():
    for widget in root.winfo_children():
        widget.destroy()