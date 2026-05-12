from tkinter import *
from tkinter import messagebox

def addition():
    num1 = int(num1_entry.get())
    num2 = int(num2_entry.get())
    result = num1 + num2
    messagebox.showinfo(message=f"addition:{result}")

window = Tk()
window.geometry('300x400')
window.title("Addition Program")
window.config(bg="#1e1e2f")

heading = Label(
    window,
    text="Addition",
    font=("arial", 18, "bold"),
    bg="#1e1e2f",
    fg="cyan",
    pady=20,
)
frame = Frame(window, pady=10) 

num1_txt = Label(frame, text="Enter first number")
num1_txt.grid(row=0, column=0)

num2_txt = Label(frame, text="Enter second number")
num2_txt.grid(row=1, column=0)

num1_entry = Entry(frame)
num1_entry.grid(row=0, column=1)

num2_entry = Entry(frame)
num2_entry.grid(row=1, column=1)

add_btn = Button(frame, text="Add", command=addition)
add_btn.grid(row=2, column=0, columnspan=2, pady=10)

frame.pack() # Pack the frame to display it on the window
window.mainloop() # Run the application and wait for user interaction. It keeps the window open until the user closes it.