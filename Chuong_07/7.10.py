import tkinter as tk
from tkinter import messagebox

def show_info():
    name = name_entry.get()
    age = int(age_entry.get())
    if age >= 18:
        message = f"Xin chào {name}\nBạn đã trưởng thành!"
    else:
        message = f"Xin chào {name}\nBạn còn nhỏ tuổi!"
    messagebox.showinfo("Thông báo", message)

window = tk.Tk()
window.title("User Info")

tk.Label(window, text="Name:").grid(row=0, column=0)
tk.Label(window, text="Age:").grid(row=1, column=0)

name_entry = tk.Entry(window)
age_entry = tk.Entry(window)
name_entry.grid(row=0, column=1)
age_entry.grid(row=1, column=1)

tk.Button(window, text="Submit", command=show_info).grid(row=2, column=1)

window.mainloop()