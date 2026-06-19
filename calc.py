import tkinter as tk

# Allow only digits in entry boxes
def only_numbers(char):
    return char.isdigit()

def add():
    a = int(entry1.get())
    b = int(entry2.get())
    result_label.config(text=a + b)

def sub():
    a = int(entry1.get())
    b = int(entry2.get())
    result_label.config(text=a - b)

def mul():
    a = int(entry1.get())
    b = int(entry2.get())
    result_label.config(text=a * b)

def div():
    a = int(entry1.get())
    b = int(entry2.get())
    result_label.config(text=a / b)

root = tk.Tk()
root.title("Basic Calculator")

# Register validation
validate = root.register(only_numbers)

# Two number inputs (digits only)
entry1 = tk.Entry(root, validate="key", validatecommand=(validate, "%S"))
entry1.pack()

entry2 = tk.Entry(root, validate="key", validatecommand=(validate, "%S"))
entry2.pack()

# Operation buttons
tk.Button(root, text="Add", command=add).pack()
tk.Button(root, text="Subtract", command=sub).pack()
tk.Button(root, text="Multiply", command=mul).pack()
tk.Button(root, text="Divide", command=div).pack()

# Result output
result_label = tk.Label(root, text=0)
result_label.pack()

root.mainloop()
