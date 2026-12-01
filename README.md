# To-Do List Application

## Internship Details

**Intern ID:** CITS9940

## 1. Project Overview

The **To-Do List Application** is a Python-based graphical application developed using Tkinter.

It provides a simple interface for managing daily tasks. Users can add new tasks, delete selected tasks, view the existing task list, and navigate through the list using a scrollbar. The application helps users keep track of their activities in an organized manner.

## 2. Source Code Details / Explanation

The project is developed using Python's built-in Tkinter library and the tkinter.font module.

The source code is divided into the following components:

**Main Window:** The Tk() function creates the main application window, while title() and geometry() define its title and dimensions.

**Font Configuration:** The Font class is used to customize the appearance of text displayed in the task list.

**Listbox:** A Listbox widget displays the tasks added by the user.

**Initial Tasks:** A predefined list of sample tasks is inserted into the Listbox when the application starts.

**Scrollbar:** A Scrollbar widget allows users to navigate through the task list.

**Entry Widget:** An Entry widget accepts new tasks from the user.

**Add Task:** The add_item() function inserts the entered task into the Listbox and clears the input field.

**Delete Task:** The delete_item() function removes the currently selected task from the Listbox.

**Buttons:** Add Item and Delete Item buttons allow users to perform the corresponding operations.

**Main Loop:** The mainloop() function keeps the application running and handles user interactions.

## 3. Instructions to Run

### Requirements

- Python 3.x
- Tkinter library
- No additional third-party libraries are required.

### Execution Steps

1. Clone or download this repository.

2. Open the project folder in a code editor or terminal.

3. Ensure that Tkinter is available in your Python installation.

4. Run the following command:

```bash
python todo_list.py
```

5. The To-Do List application window will appear.

6. Enter a task in the input field and click Add Item to add it to the list.

7. Select an existing task and click Delete Item to remove it.

## 4. Output

The program opens a graphical interface that allows users to manage their tasks through interactive widgets.

### Available Features

- Display predefined sample tasks.
- Add new tasks to the list.
- Delete selected tasks.
- View tasks using a Listbox.
- Navigate through the task list using a scrollbar.

### Execution Evidence

A screenshot of the graphical application demonstrating the task list, input field, scrollbar, and action buttons is included below.

### Application Interface

![To-Do List Application](Screenshots/todo-list-interface.png)