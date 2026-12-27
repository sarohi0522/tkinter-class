from tkinter import *
from datetime import date

window = Tk()
window.title('Geting started with  widgets')
window.geometry('400x300')

def display():
    name = name_entry.get()

    global message
    message = "Welcome to the Application! /nToday's date is:"
    greet = "Hello" + name + "\n"

    text.insert(END, greet)
    text.insert(END, message)
    text.insert(END, date.today())


lbl = Label(text="Hey There!" , bg='grey' , fg = 'white' , width="300")
lbl.pack()

lblname = Label(text = "Full Name" , bg = "blue" , fg="black")
lblname.pack()

name_entry = Entry()
name_entry.pack()


btn = Button(text="display" , bg="#000" , fg="#fff" , command=display)
btn.pack()

text = Text(height="3")
text.pack()

window.mainloop()
