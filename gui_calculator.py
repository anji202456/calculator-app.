from tkinter import *

# WINDOW
root = Tk()
root.title("Dark Calculator")
root.geometry("320x450")
root.configure(bg="black")

# DISPLAY
entry = Entry(
    root,
    width=18,
    font=("Arial", 24),
    borderwidth=5,
    bg="black",
    fg="white",
    justify="right"
)

entry.grid(row=0, column=0, columnspan=4,
           padx=10, pady=20)

# FUNCTIONS

def click(value):

    current = entry.get()

    entry.delete(0, END)

    entry.insert(END, current + str(value))


def clear():

    entry.delete(0, END)


def calculate():

    try:

        result = eval(entry.get())

        entry.delete(0, END)

        entry.insert(0, result)

    except:

        entry.delete(0, END)

        entry.insert(0, "Error")


# BUTTON STYLE

button_style = {
    "font": ("Arial", 16),
    "bg": "#333333",
    "fg": "white",
    "width": 5,
    "height": 2
}

# NUMBER BUTTONS

Button(root, text="7",
       command=lambda: click(7),
       **button_style).grid(row=1, column=0, padx=5, pady=5)

Button(root, text="8",
       command=lambda: click(8),
       **button_style).grid(row=1, column=1, padx=5, pady=5)

Button(root, text="9",
       command=lambda: click(9),
       **button_style).grid(row=1, column=2, padx=5, pady=5)

Button(root, text="/",
       command=lambda: click("/"),
       bg="orange",
       fg="white",
       width=5,
       height=2,
       font=("Arial", 16)).grid(row=1, column=3, padx=5, pady=5)

Button(root, text="4",
       command=lambda: click(4),
       **button_style).grid(row=2, column=0, padx=5, pady=5)

Button(root, text="5",
       command=lambda: click(5),
       **button_style).grid(row=2, column=1, padx=5, pady=5)

Button(root, text="6",
       command=lambda: click(6),
       **button_style).grid(row=2, column=2, padx=5, pady=5)

Button(root, text="*",
       command=lambda: click("*"),
       bg="orange",
       fg="white",
       width=5,
       height=2,
       font=("Arial", 16)).grid(row=2, column=3, padx=5, pady=5)

Button(root, text="1",
       command=lambda: click(1),
       **button_style).grid(row=3, column=0, padx=5, pady=5)

Button(root, text="2",
       command=lambda: click(2),
       **button_style).grid(row=3, column=1, padx=5, pady=5)

Button(root, text="3",
       command=lambda: click(3),
       **button_style).grid(row=3, column=2, padx=5, pady=5)

Button(root, text="-",
       command=lambda: click("-"),
       bg="orange",
       fg="white",
       width=5,
       height=2,
       font=("Arial", 16)).grid(row=3, column=3, padx=5, pady=5)

Button(root, text="0",
       command=lambda: click(0),
       **button_style).grid(row=4, column=0, padx=5, pady=5)

Button(root, text="C",
       command=clear,
       bg="red",
       fg="white",
       width=5,
       height=2,
       font=("Arial", 16)).grid(row=4, column=1, padx=5, pady=5)

Button(root, text="=",
       command=calculate,
       bg="green",
       fg="white",
       width=5,
       height=2,
       font=("Arial", 16)).grid(row=4, column=2, padx=5, pady=5)

Button(root, text="+",
       command=lambda: click("+"),
       bg="orange",
       fg="white",
       width=5,
       height=2,
       font=("Arial", 16)).grid(row=4, column=3, padx=5, pady=5)

# RUN WINDOW
root.mainloop()