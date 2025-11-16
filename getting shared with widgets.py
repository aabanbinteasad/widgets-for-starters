from tkinter import*
from datetime import date

root = Tk()
root.title("Shared With Widgets")
root.geometry("300x200")

lbl = Label(text="Hey there!", fg="white", bg = "yellow", height=1, width=300)

name_lbl = Label(text="Name:", bg="lightblue")
name_entry = Entry()

def display():
    name = name_entry.get()
    global message
    message = "Welcome to the Application! \n Today's date is:"
    greet = "Hello!" +name+ "\n"

    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END, date.today())

text_box = Text(height=3)

btn = Button(text="Submit" , command=display , height=1 , bg="lightgreen")
lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()

root.mainloop()