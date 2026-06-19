import mysql.connector
from mysql.connector import Error
from tkinter import messagebox

from config import DB_CONFIG


def get_connection():
    try:
        return mysql.connector.connect(**DB_CONFIG)
    except Error as e:
        messagebox.showerror("Database Error", f"Could not connect to MySQL:\n{e}")
        return None


def create_table_if_not_exists():
    conn = get_connection()
    if conn is None:
        return
    cursor = conn.cursor()
    cursor.execute()
    conn.commit()
    cursor.close()
    conn.close()


def db_add_employee(name, department, position, salary):
    conn = get_connection()
    if conn is None:
        return False
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO employees (name, department, position, salary) VALUES (%s, %s, %s, %s)",
            (name, department, position, salary)
        )
        conn.commit()
        return True
    except Error as e:
        messagebox.showerror("Database Error", str(e))
        return False
    finally:
        cursor.close()
        conn.close()


def db_remove_employee(emp_id):
    conn = get_connection()
    if conn is None:
        return False
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT * FROM employees WHERE emp_id = %s", (emp_id,))
        if cursor.fetchone() is None:
            messagebox.showwarning("Not Found", f"No employee with ID {emp_id}")
            return False
        cursor.execute("DELETE FROM employees WHERE emp_id = %s", (emp_id,))
        conn.commit()
        return True
    except Error as e:
        messagebox.showerror("Database Error", str(e))
        return False
    finally:
        cursor.close()
        conn.close()


def db_promote_employee(emp_id, hike_amount, new_position=None):
    
    conn = get_connection()
    if conn is None:
        return False
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("SELECT * FROM employees WHERE emp_id = %s", (emp_id,))
        row = cursor.fetchone()
        if row is None:
            messagebox.showwarning("Not Found", f"No employee with ID {emp_id}")
            return False

        new_salary = row["salary"] + hike_amount
        position_to_set = new_position if new_position else row["position"]

        update_cursor = conn.cursor()
        update_cursor.execute(
            "UPDATE employees SET salary = %s, position = %s WHERE emp_id = %s",
            (new_salary, position_to_set, emp_id)
        )
        conn.commit()
        update_cursor.close()
        return True
    except Error as e:
        messagebox.showerror("Database Error", str(e))
        return False
    finally:
        cursor.close()
        conn.close()


def db_fetch_all_employees():
    conn = get_connection()
    if conn is None:
        return []
    cursor = conn.cursor()
    try:
        cursor.execute(
            "SELECT emp_id, name, department, position, salary FROM employees ORDER BY emp_id"
        )
        return cursor.fetchall()
    except Error as e:
        messagebox.showerror("Database Error", str(e))
        return []
    finally:
        cursor.close()
        conn.close()
