from tkinter import *
from tkinter import messagebox

def submit():
    val1 = x.get()
    val2 = y.get()
    val3 = z.get()

    course=''

    if val1:
        course += "Python "
    if val2:
        course += "Java "
    if val3:
        course += "C++ "
    if(course == ''):    
        course = "No course selected"

    messagebox.showinfo("Selection", f"You selected: {course}")

window= Tk()

window.geometry('300x400')
window.title("Checkbutton Demo")

x= IntVar()
y= IntVar()
z= IntVar()

txt = Label(window, text="please select your course: ")
txt.pack()

chk1 = Checkbutton(window, text="Python", variable=x)
chk1.pack()

chk2 = Checkbutton(window, text="Java", variable=y)
chk2.pack()

chk3 = Checkbutton(window, text="C++", variable=z)
chk3.pack()

btn = Button(window, text="submit", command=submit)
btn.pack()

window.mainloop()
