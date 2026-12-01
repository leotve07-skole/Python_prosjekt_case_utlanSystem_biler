import tkinter as tk

root = tk.Tk()
root.title("111")
root.geometry("600x400")

def create_input(width, padding, text):
    entry = tk.Entry(root, width=width, fg="gray")
    entry.pack(pady=padding)
    entry.bind("<FocusIn>", lambda e: entry.delete(0, "end") if entry.get() == text else None)
    entry.bind("<FocusOut>", lambda e: entry.insert(0, text) if not entry.get() else None)
    entry.insert(0, text)
    entry.get()

    return entry
def create_button(command, text, padding):
    tk.Button(root, text=text, command=command).pack(pady=padding)

def create_text(text, padding):
    label = tk.Label(root, text=text)
    label.pack(pady=padding)
    return label

def clear_screen():
    for widget in root.winfo_children():
        widget.destroy()