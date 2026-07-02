import tkinter as tk

def calculate():

    n1 = int(num1.get())
    n2 = int(num2.get())

    result.config(text=f"Sum = {n1+n2}")

root = tk.Tk()

root.title("Calculator")

tk.Label(root, text="First Number").pack()

num1 = tk.Entry(root)
num1.pack()

tk.Label(root, text="Second Number").pack()

num2 = tk.Entry(root)
num2.pack()

tk.Button(root, text="Add", command=calculate).pack()

result = tk.Label(root, text="")
result.pack()

root.mainloop()