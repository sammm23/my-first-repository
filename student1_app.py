import tkinter as tk
from tkinter import ttk, messagebox

students = []

def add_student():
    name = name_entry.get()
    roll = roll_entry.get()
    clas = class_entry.get()

    if name == "" or roll == "" or clas == "":
        messagebox.showwarning("Input Error", "Please fill all fields")
        return

    students.append([name, roll, clas])

    # add to table
    table.insert("", "end", values=(name, roll, clas))

    name_entry.delete(0, tk.END)
    roll_entry.delete(0, tk.END)
    class_entry.delete(0, tk.END)

    messagebox.showinfo("Success", "Student added successfully!")


# main window
root = tk.Tk()
root.title("Student App")
root.geometry("500x400")

# Notebook = Tabs
tabs = ttk.Notebook(root)
tabs.pack(expand=1, fill="both")

# ---------------- HOME TAB ----------------
home_tab = ttk.Frame(tabs)
tabs.add(home_tab, text="Home")

home_label = tk.Label(home_tab, text="🏠 Welcome to Student App",
                      font=("Arial", 16))
home_label.pack(pady=40)

# ---------------- FORM TAB ----------------
form_tab = ttk.Frame(tabs)
tabs.add(form_tab, text="Student Form")

tk.Label(form_tab, text="Student Name").pack(pady=5)
name_entry = tk.Entry(form_tab)
name_entry.pack()

tk.Label(form_tab, text="Roll Number").pack(pady=5)
roll_entry = tk.Entry(form_tab)
roll_entry.pack()

tk.Label(form_tab, text="Class").pack(pady=5)
class_entry = tk.Entry(form_tab)
class_entry.pack()

tk.Button(form_tab, text="Add Student", command=add_student).pack(pady=15)

# ---------------- TABLE TAB ----------------
table_tab = ttk.Frame(tabs)
tabs.add(table_tab, text="Student Table")

table = ttk.Treeview(table_tab, columns=("Name", "Roll", "Class"), show="headings")
table.heading("Name", text="Name")
table.heading("Roll", text="Roll")
table.heading("Class", text="Class")
table.pack(expand=1, fill="both", pady=20)


root.mainloop()
