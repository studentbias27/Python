import tkinter as tk
from time import strftime

root = tk.Tk()
root.title('Digital Clock + Timer + Stopwatch')

# Digital clock

def update_clock():
    string = strftime("%H:%M:%S %p\n%D\n%A")
    clock_label.config(text=string)
    check_alarm()
    clock_label.after(1000, update_clock)



clock_label = tk.Label(root, font=("calibri", 40, "bold"), background="gray", foreground="blue")
clock_label.pack(pady=10)




update_clock()
root.mainloop()