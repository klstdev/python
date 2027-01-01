import tkinter as tk
from time import strftime

root = tk.Tk()
root.title("clock")
root.configure(bg="#111111")

label = tk.Label(
    root,
    font=("Consolas", 48, "bold"),
    bg="#111111",
    fg="#FFFFFF",
    padx=30,
    pady=20,
)

label.pack(anchor="center")

def update():
    current_time = strftime("%Y-%m-%d %H:%M:%S")
    label.config(text=current_time)
    label.after(1000, update)
update()
root.mainloop()
