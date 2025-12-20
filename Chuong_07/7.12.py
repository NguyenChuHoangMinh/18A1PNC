import tkinter as tk

def calc_bmi():
    w = float(weight.get())
    h = float(height.get())
    bmi = w / (h*h)
    result.config(text=f"BMI: {bmi:.2f}")

window = tk.Tk()
window.title("BMI Calculator")

tk.Label(window, text="Weight (kg):").pack()
weight = tk.Entry(window)
weight.pack()

tk.Label(window, text="Height (m):").pack()
height = tk.Entry(window)
height.pack()

tk.Button(window, text="Calculate BMI", command=calc_bmi).pack()
result = tk.Label(window, text="")
result.pack()

window.mainloop()