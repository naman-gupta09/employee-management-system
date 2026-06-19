import tkinter as tk
from tkinter import ttk, messagebox

from database import (
    db_add_employee,
    db_remove_employee,
    db_promote_employee,
    db_fetch_all_employees,
)


class EmployeeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Employee Management System")
        self.root.geometry("750x520")
        self.root.resizable(False, False)

        self.build_input_form()
        self.build_buttons()
        self.build_table()

        self.refresh_table()

    # ---- form ----
    def build_input_form(self):
        frame = tk.LabelFrame(self.root, text="Employee Details", padx=10, pady=10)
        frame.place(x=10, y=10, width=730, height=130)

        tk.Label(frame, text="Emp ID:").grid(row=0, column=0, sticky="w")
        self.emp_id_var = tk.StringVar()
        tk.Entry(frame, textvariable=self.emp_id_var, width=12).grid(row=0, column=1, padx=5, pady=4)

        tk.Label(frame, text="Name:").grid(row=0, column=2, sticky="w")
        self.name_var = tk.StringVar()
        tk.Entry(frame, textvariable=self.name_var, width=20).grid(row=0, column=3, padx=5, pady=4)

        tk.Label(frame, text="Department:").grid(row=1, column=0, sticky="w")
        self.dept_var = tk.StringVar()
        tk.Entry(frame, textvariable=self.dept_var, width=12).grid(row=1, column=1, padx=5, pady=4)

        tk.Label(frame, text="Position:").grid(row=1, column=2, sticky="w")
        self.position_var = tk.StringVar()
        tk.Entry(frame, textvariable=self.position_var, width=20).grid(row=1, column=3, padx=5, pady=4)

        tk.Label(frame, text="Salary:").grid(row=2, column=0, sticky="w")
        self.salary_var = tk.StringVar()
        tk.Entry(frame, textvariable=self.salary_var, width=12).grid(row=2, column=1, padx=5, pady=4)

        tk.Label(frame, text="Hike Amount\n(promote only):").grid(row=2, column=2, sticky="w")
        self.hike_var = tk.StringVar()
        tk.Entry(frame, textvariable=self.hike_var, width=20).grid(row=2, column=3, padx=5, pady=4)

    # ---- buttons ----
    def build_buttons(self):
        frame = tk.Frame(self.root)
        frame.place(x=10, y=150, width=730, height=40)

        tk.Button(frame, text="Add Employee", width=15, command=self.add_employee).pack(side="left", padx=5)
        tk.Button(frame, text="Remove Employee", width=15, command=self.remove_employee).pack(side="left", padx=5)
        tk.Button(frame, text="Promote Employee", width=15, command=self.promote_employee).pack(side="left", padx=5)
        tk.Button(frame, text="Display / Refresh", width=15, command=self.refresh_table).pack(side="left", padx=5)
        tk.Button(frame, text="Clear Fields", width=12, command=self.clear_fields).pack(side="left", padx=5)

    # ---- table ----
    def build_table(self):
        columns = ("emp_id", "name", "department", "position", "salary")
        self.tree = ttk.Treeview(self.root, columns=columns, show="headings", height=15)

        headings = {"emp_id": "ID", "name": "Name", "department": "Department",
                    "position": "Position", "salary": "Salary"}
        widths = {"emp_id": 50, "name": 150, "department": 150, "position": 150, "salary": 100}

        for col in columns:
            self.tree.heading(col, text=headings[col])
            self.tree.column(col, width=widths[col], anchor="center")

        self.tree.place(x=10, y=200, width=730, height=300)
        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)

    # ---- helpers ----
    def clear_fields(self):
        self.emp_id_var.set("")
        self.name_var.set("")
        self.dept_var.set("")
        self.position_var.set("")
        self.salary_var.set("")
        self.hike_var.set("")

    def on_row_select(self, event):
        """Clicking a row loads its values into the form - handy before Remove/Promote."""
        selected = self.tree.focus()
        if not selected:
            return
        values = self.tree.item(selected, "values")
        self.emp_id_var.set(values[0])
        self.name_var.set(values[1])
        self.dept_var.set(values[2])
        self.position_var.set(values[3])
        self.salary_var.set(values[4])

    # ---- button actions ----
    def add_employee(self):
        name = self.name_var.get().strip()
        department = self.dept_var.get().strip()
        position = self.position_var.get().strip()
        salary = self.salary_var.get().strip()

        if not (name and department and position and salary):
            messagebox.showwarning("Missing Data", "Please fill Name, Department, Position and Salary.")
            return
        try:
            salary = float(salary)
        except ValueError:
            messagebox.showerror("Invalid Input", "Salary must be a number.")
            return

        if db_add_employee(name, department, position, salary):
            messagebox.showinfo("Success", f"Employee '{name}' added.")
            self.clear_fields()
            self.refresh_table()

    def remove_employee(self):
        emp_id = self.emp_id_var.get().strip()
        if not emp_id:
            messagebox.showwarning("Missing Data", "Please enter the Emp ID to remove.")
            return
        try:
            emp_id = int(emp_id)
        except ValueError:
            messagebox.showerror("Invalid Input", "Emp ID must be a number.")
            return

        if not messagebox.askyesno("Confirm", f"Remove employee with ID {emp_id}?"):
            return

        if db_remove_employee(emp_id):
            messagebox.showinfo("Success", f"Employee {emp_id} removed.")
            self.clear_fields()
            self.refresh_table()

    def promote_employee(self):
        emp_id = self.emp_id_var.get().strip()
        hike = self.hike_var.get().strip()
        new_position = self.position_var.get().strip()  

        if not emp_id or not hike:
            messagebox.showwarning("Missing Data", "Please enter Emp ID and Hike Amount.")
            return
        try:
            emp_id = int(emp_id)
            hike = float(hike)
        except ValueError:
            messagebox.showerror("Invalid Input", "Emp ID and Hike Amount must be numbers.")
            return

        if db_promote_employee(emp_id, hike, new_position if new_position else None):
            messagebox.showinfo("Success", f"Employee {emp_id} promoted.")
            self.clear_fields()
            self.refresh_table()

    def refresh_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for emp in db_fetch_all_employees():
            self.tree.insert("", "end", values=emp)
