#Creating a GUI to create an account

from tkinter import *

window = Tk()
window.title("Create Account")
window.geometry("400x300")

frame = Frame(master = window, height = 300, width = 400, bg = "#F8FAFC")


lbl1 = Label(master = frame,  text = "Enter your name: ", fg = "#48A14D", bg = "#28282B")
lbl2 = Label(master = frame, text = "Enter your email: ", fg = "#48A14D", bg = "#28282B")
lbl3 = Label(master = frame, text = "Enter your password: ", fg = "#48A14D", bg = "#28282B")

name_entry = Entry(frame)
email_entry = Entry(frame)
password_entry = Entry(frame, show = "*")

text_box = Text(master = frame, fg = "#48A14D", bg = "#28282B")

def display():
    name = name_entry.get()
    message = "Hey!" + name  + "\n You have successfully created an account!"
    text_box.insert(END, message)

btn = Button(master = frame, text = "Create Account", command = display, fg = "#48A14D", bg = "#28282B")

frame.place(x = 0, y = 0)
lbl1.place(x = 10, y = 10)
lbl2.place(x = 10, y = 50)
lbl3.place(x = 10, y = 90)
email_entry.place(x = 150, y = 50)
name_entry.place(x = 150, y = 10)
password_entry.place(x = 150, y = 90)   
btn.place(x = 150, y = 130)
text_box.place(x = 10, y = 170)

window.mainloop()