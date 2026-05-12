from tkinter import * 

window = Tk()

window.geometry("300x400") # Set the size of the window to 300 pixels wide and 400 pixels tall
window.title("My First GUI") # Set the title of the window to "My First GUI"
window.configure(bg="#1e1e2f") # Set the background color of the window to a dark shade of blue using a hexadecimal color code

txt = Label(window, 
        text="Hello World!", 
        font=("Arial", 18, "bold"), 
        bg="#1e1e2f",
        fg="cyan",
        padx= 20,
        pady= 20)

txt.pack() # pack() method is used to display the widget on the window

window.mainloop() # mainloop() method is used to run the application and wait for user interaction. It keeps the window open until the user closes it.



