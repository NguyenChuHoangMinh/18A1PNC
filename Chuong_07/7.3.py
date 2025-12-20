import tkinter as tk

window = tk.Tk()
window.title("Bài 7.3")

label = tk.Label(
    window,
    text="Lập trình Python nâng cao",
    font=("Arial", 16, "bold")
)

label.pack(padx=20, pady=20)

window.mainloop()