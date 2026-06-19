import tkinter as tk

from database import create_table_if_not_exists
from gui import EmployeeApp


def main():
    create_table_if_not_exists()
    root = tk.Tk()
    EmployeeApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
