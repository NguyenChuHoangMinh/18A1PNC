import tkinter as tk

def reverse_text():
    s = entry.get()
    result = ""
    for i in range(len(s)-1, -1, -1):
        result += s[i]
    label_result.config(text=result)

window = tk.Tk()
window.title("Reverse String")

tk.Label(window, text="Enter a word:").pack()
entry = tk.Entry(window, width=30)
entry.pack()

tk.Button(window, text="Validate", command=reverse_text).pack()
label_result = tk.Label(window, text="")
label_result.pack()

window.mainloop()