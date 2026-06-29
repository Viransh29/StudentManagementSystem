import tkinter as tk
from tkinter import ttk, messagebox
from database import Database

db = Database()


class StudentGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("900x500")

        self.name = tk.StringVar()
        self.age = tk.StringVar()
        self.gender = tk.StringVar()
        self.course = tk.StringVar()
        self.semester = tk.StringVar()
        self.phone = tk.StringVar()
        self.email = tk.StringVar()
        self.search = tk.StringVar()

        tk.Label(root, text="Name").grid(row=0, column=0, padx=10, pady=5)
        tk.Entry(root, textvariable=self.name).grid(row=0, column=1)

        tk.Label(root, text="Age").grid(row=1, column=0)
        tk.Entry(root, textvariable=self.age).grid(row=1, column=1)

        tk.Label(root, text="Gender").grid(row=2, column=0)
        tk.Entry(root, textvariable=self.gender).grid(row=2, column=1)

        tk.Label(root, text="Course").grid(row=3, column=0)
        tk.Entry(root, textvariable=self.course).grid(row=3, column=1)

        tk.Label(root, text="Semester").grid(row=4, column=0)
        tk.Entry(root, textvariable=self.semester).grid(row=4, column=1)

        tk.Label(root, text="Phone").grid(row=5, column=0)
        tk.Entry(root, textvariable=self.phone).grid(row=5, column=1)

        tk.Label(root, text="Email").grid(row=6, column=0)
        tk.Entry(root, textvariable=self.email).grid(row=6, column=1)

        tk.Button(root, text="Add", width=12, command=self.add_student).grid(row=7, column=0, pady=10)
        tk.Button(root, text="Update", width=12, command=self.update_student).grid(row=7, column=1)
        tk.Button(root, text="Delete", width=12, command=self.delete_student).grid(row=7, column=2)
        tk.Button(root, text="Clear", width=12, command=self.clear).grid(row=7, column=3)

        tk.Entry(root, textvariable=self.search).grid(row=8, column=0, padx=10)
        tk.Button(root, text="Search", command=self.search_student).grid(row=8, column=1)
        tk.Button(root, text="Show All", command=self.show_students).grid(row=8, column=2)

        # Table
        columns = ("ID", "Name", "Age", "Gender", "Course", "Semester", "Phone", "Email")

        self.tree = ttk.Treeview(root, columns=columns, show="headings", height=10)

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)

        self.tree.grid(row=9, column=0, columnspan=8, padx=10, pady=10)

        self.tree.bind("<<TreeviewSelect>>", self.select_student)

        self.selected_id = None

        self.show_students()


    def show_students(self):
        self.tree.delete(*self.tree.get_children())

        for row in db.fetch():
            self.tree.insert("", tk.END, values=row)

    def add_student(self):
        if self.name.get() == "":
            messagebox.showerror("Error", "Name is required")
            return

        db.insert(
            self.name.get(),
            self.age.get(),
            self.gender.get(),
            self.course.get(),
            self.semester.get(),
            self.phone.get(),
            self.email.get()
        )

        self.show_students()
        self.clear()

    def select_student(self, event):
        selected = self.tree.focus()

        if selected:
            values = self.tree.item(selected, "values")

            self.selected_id = values[0]

            self.name.set(values[1])
            self.age.set(values[2])
            self.gender.set(values[3])
            self.course.set(values[4])
            self.semester.set(values[5])
            self.phone.set(values[6])
            self.email.set(values[7])

    def update_student(self):
        if self.selected_id is None:
            return

        db.update(
            self.selected_id,
            self.name.get(),
            self.age.get(),
            self.gender.get(),
            self.course.get(),
            self.semester.get(),
            self.phone.get(),
            self.email.get()
        )

        self.show_students()
        self.clear()

    def delete_student(self):
        if self.selected_id is None:
            return

        db.delete(self.selected_id)
        self.show_students()
        self.clear()

    def search_student(self):
        self.tree.delete(*self.tree.get_children())

        for row in db.search(self.search.get()):
            self.tree.insert("", tk.END, values=row)

    def clear(self):
        self.selected_id = None

        self.name.set("")
        self.age.set("")
        self.gender.set("")
        self.course.set("")
        self.semester.set("")
        self.phone.set("")
        self.email.set("")
        self.search.set("")