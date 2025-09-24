import tkinter as tk #tkinter is python standard library for building GUI
from time import strftime # function that formats time into a readable string (like 12:34:56 PM).

root = tk.Tk() #creates the main application window(called the root window)
root.title("Digital Clock") 

def time():
    string = strftime('%H:%M:%S %p \n %D') 
    label.config(text=string)
    label.after(1000,time)


label = tk.Label(root, 
                 font=('calibri', 50, 'bold'),
                    background='light blue', 
                    foreground='black')
label.pack(anchor='center') 

time()

root.mainloop()

 