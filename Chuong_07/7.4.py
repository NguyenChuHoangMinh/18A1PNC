import tkinter as tk

def submit():
    print("Student Name:", name_entry.get())
    print("Student ID:", id_entry.get())
    print("Password:", pass_entry.get())

window = tk.Tk()
window.title("Student Login")

tk.Label(window, text="Student Name:").grid(row=0, column=0, padx=5, pady=5)
tk.Label(window, text="Student ID:").grid(row=1, column=0, padx=5, pady=5)
tk.Label(window, text="Password:").grid(row=2, column=0, padx=5, pady=5)

name_entry = tk.Entry(window)
id_entry = tk.Entry(window)
pass_entry = tk.Entry(window, show="*")

name_entry.grid(row=0, column=1)
id_entry.grid(row=1, column=1)
pass_entry.grid(row=2, column=1)

tk.Button(window, text="Submit", command=submit).grid(row=3, column=1, pady=10)

window.mainloop()