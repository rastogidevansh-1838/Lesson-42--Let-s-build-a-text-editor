from tkinter import *
root = Tk()
root.title("Income Tax Calculator")
root.geometry("400x400")
def first_number():
    num1 = int(entry.get())
    label.config(text="Enter your tax deductions:")
    entry.delete(0, END)
    button.config(command=lambda: second_number(num1))
def second_number(num1):
    num2 = int(entry.get())
    result = num1 - num2
    label.config(text=f"{num1} - {num2} = {result}")
label = Label(root, text="Enter your income:")
label.pack(pady=10)
entry = Entry(root, width=20)
entry.pack(pady=5)
button = Button(root, text="Calculate Tax", command=first_number)
button.pack(pady=10)
def first_number():
    try:
        num1 = int(entry.get())
        label.config(text="Enter your tax deductions:")
        entry.delete(0, END)
        button.config(command=lambda: second_number(num1))
    except ValueError:
        label.config(text="Please enter a valid number!")
def second_number(num1):
    try:
        num2 = int(entry.get())
        result = num1 - num2
        label.config(text=f"{num1} - {num2} = {result}")
    except ValueError:
        label.config(text="Please enter a valid number!")
root.mainloop()