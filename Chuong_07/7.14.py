import tkinter as tk

def calc_fare():
    km = float(entry.get())
    fare = 12000
    if km > 0.8:
        fare += (km - 0.8) * 15000
    result.config(text=f"Taxi fare: {fare:.0f} VND")

window = tk.Tk()
window.title("Taxi Fare")

tk.Label(window, text="Enter distance (km):").pack()
entry = tk.Entry(window)
entry.pack()

tk.Button(window, text="Calculate", command=calc_fare).pack()
result = tk.Label(window, text="")
result.pack()

window.mainloop()