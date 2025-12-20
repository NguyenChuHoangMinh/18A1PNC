import tkinter as tk
from math import gcd

def calculate():
    a = int(e1.get())
    b = int(e2.get())
    if choice.get() == "GCD":
        res = gcd(a, b)
        result.config(text=f"GCD({a},{b}) = {res}")
    else:
        res = a * b // gcd(a, b)
        result.config(text=f"LCM({a},{b}) = {res}")

window = tk.Tk()
window.title("GCD & LCM")

tk.Label(window, text="Enter value of m:").grid(row=0, column=0)
tk.Label(window, text="Enter value of n:").grid(row=1, column=0)

e1 = tk.Entry(window)
e2 = tk.Entry(window)
e1.grid(row=0, column=1)
e2.grid(row=1, column=1)

choice = tk.StringVar(value="GCD")
tk.OptionMenu(window, choice, "GCD", "LCM").grid(row=2, column=1)

tk.Button(window, text="Calculate", command=calculate).grid(row=3, column=1)
result = tk.Label(window, text="")
result.grid(row=4, column=1)

window.mainloop()