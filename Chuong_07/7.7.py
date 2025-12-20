import tkinter as tk

def calc_sum():
    n = int(entry.get())
    s = sum(range(1, n+1))
    result.config(text=f"The sum is 1 + 2 + ... + {n} = {s}")

window = tk.Tk()
window.title("Sum Calculator")

tk.Label(window, text="Enter value of integer N:").pack()
entry = tk.Entry(window)
entry.pack()

tk.Button(window, text="Validate", command=calc_sum).pack()
result = tk.Label(window, text="")
result.pack()

window.mainloop()