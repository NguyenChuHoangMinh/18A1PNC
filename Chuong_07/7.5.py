import tkinter as tk
from PIL import Image, ImageTk

window = tk.Tk()
window.title("Chương trình xem ảnh")

img = Image.open("18A1PNC/Chuong_07/anh.JPG")
photo = ImageTk.PhotoImage(img)

label = tk.Label(window, image=photo)
label.pack()

window.mainloop()