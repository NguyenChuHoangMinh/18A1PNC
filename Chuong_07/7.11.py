import tkinter as tk
from tkinter import messagebox

can = ["Giáp","Ất","Bính","Đinh","Mậu","Kỷ","Canh","Tân","Nhâm","Quý"]
chi = ["Tý","Sửu","Dần","Mão","Thìn","Tỵ","Ngọ","Mùi","Thân","Dậu","Tuất","Hợi"]

def convert():
    year = int(entry.get())
    name = can[year % 10] + " " + chi[year % 12]
    messagebox.showinfo("Kết quả", f"Năm âm lịch: {name}")

window = tk.Tk()
window.title("Can Chi")

tk.Label(window, text="Enter year:").pack()
entry = tk.Entry(window)
entry.pack()
tk.Button(window, text="Convert", command=convert).pack()

window.mainloop()