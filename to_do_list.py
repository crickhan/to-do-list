''' 
This program creates a graphical To-Do List application using Tkinter.
It allows users to add and delete tasks, view the task list, and navigate through it using a scrollbar.
'''

from tkinter import *
from tkinter.font import Font
import os


root = Tk()
root.title("MyToDoList")
root.geometry("600x500")
icon_path = os.path.join(os.path.dirname(__file__), "todoicon.png")
icon = PhotoImage(file=icon_path)
root.iconphoto(True, icon)

# Defining Font
my_font = Font(
    family="SHOWG",
    size=30,
    weight="bold")

my_frame = Frame(root)
my_frame.pack(pady=10)

# Creating Listbox
my_list = Listbox(my_frame,
    font=my_font,
    width=25,
    height=5,
    bg="SystemButtonFace",
    bd=0,
    fg="#464646",
    highlightthickness=0,
    selectbackground="#a6a6a6",
    activestyle="none"

    )

my_list.pack(side=LEFT, fill=BOTH)

# Creating dummy list
stuff = ["Drink water", "Go for a walk", "Meditation", "Workout"]
# Adding dummy list to list box
for item in stuff:
    my_list.insert(END, item)


# Creating scrollbar
my_scrollbar = Scrollbar(my_frame)
my_scrollbar.pack(side=RIGHT, fill=BOTH)

# Adding scrollbar
my_list.config(yscrollcommand=my_scrollbar.set)
my_scrollbar.config(command=my_list.yview)

# Creating entry box to add items to the list
my_entry = Entry(root, font=("Helvetica", 24))
my_entry.pack(pady=20)


# Creating a button frame
button_frame = Frame(root)
button_frame.pack(pady=20)

# Functions
def delete_item():
    my_list.delete(ANCHOR)
def add_item():
    task = my_entry.get().strip()

    if task:
        my_list.insert(END, task)
        my_entry.delete(0, END)
    else:
        print("Please enter a task!")

# Adding some buttons
delete_button = Button(button_frame, text="Delete Item", command=delete_item)
add_button = Button(button_frame, text="Add Item", command=add_item)

delete_button.grid(row=0, column=0)
add_button.grid(row=0, column=1, padx=20)


root.mainloop()