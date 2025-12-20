import tkinter as tk
from tkinter import messagebox

def show():
    messagebox.showinfo("Lập trình hướng đối tượng",
                        "Giải phương trình bậc 2")

window = tk.Tk()
window.title("Hệ thống bài tập nâng cao Python")

menu = tk.Menu(window)
window.config(menu=menu)

chap1 = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="Chương 1", menu=chap1)
chap1.add_command(label="1.1", command=show)
chap1.add_separator()
chap1.add_command(label="Exit", command=window.quit)

window.mainloop()