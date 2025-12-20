#Liệt kê số ước
n = int(input("Enter N: "))
print("Divisors:", end=" ")
for i in range(1, n+1):
    if n % i == 0:
        print(i, end=" ")

#Gui liệt kê ước số
import tkinter as tk

def find_divisors():
    n = int(entry.get())
    res = ""
    for i in range(1, n+1):
        if n % i == 0:
            res += str(i) + " "
    result.config(text=res)

window = tk.Tk()
window.title("Divisors")

tk.Label(window, text="Enter the value of N").pack()
entry = tk.Entry(window)
entry.pack()

tk.Button(window, text="Validate", command=find_divisors).pack()
result = tk.Label(window, text="")
result.pack()

window.mainloop()