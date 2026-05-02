import sqlite3
from tkinter import *
from tkinter import ttk, messagebox

# Database setup
conn = sqlite3.connect('attendance.db')
cursor = conn.cursor()
cursor.execute('''
    CREATE TABLE IF NOT EXISTS attendance (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        roll_no TEXT,
        name TEXT,
        date TEXT,
        status TEXT
    )
''')
conn.commit()

# Functions
def add_record():
    roll = roll_no_entry.get()
    name = name_entry.get()
    date = date_entry.get()
    status = status_combo.get()

    if roll == "" or name == "" or date == "" or status == "":
        messagebox.showwarning("Warning", "All fields are required!")
    else:
        cursor.execute("INSERT INTO attendance (roll_no, name, date, status) VALUES (?, ?, ?, ?)",
                       (roll, name, date, status))
        conn.commit()
        messagebox.showinfo("Success", "Record added successfully!")
        clear_fields()
        fetch_records()

def fetch_records():
    cursor.execute("SELECT * FROM attendance")
    rows = cursor.fetchall()
    attendance_table.delete(*attendance_table.get_children())
    for row in rows:
        attendance_table.insert("", END, values=row)

def delete_record():
    selected = attendance_table.focus()
    if selected == "":
        messagebox.showwarning("Warning", "Please select a record to delete")
        return
    data = attendance_table.item(selected)
    id = data['values'][0]
    cursor.execute("DELETE FROM attendance WHERE id=?", (id,))
    conn.commit()
    messagebox.showinfo("Deleted", "Record deleted successfully!")
    fetch_records()

def clear_fields():
    roll_no_entry.delete(0, END)
    name_entry.delete(0, END)
    date_entry.delete(0, END)
    status_combo.set("")

# GUI setup
root = Tk()
root.title("Attendance Management System")
root.geometry("800x500")
root.config(bg="#f0f8ff")

title = Label(root, text="Attendance Management System", font=("Arial", 20, "bold"), bg="#4682B4", fg="white")
title.pack(side=TOP, fill=X)

frame = Frame(root, bg="#f0f8ff")
frame.place(x=20, y=60, width=760, height=150)

Label(frame, text="Roll No:", bg="#f0f8ff", font=("Arial", 12)).grid(row=0, column=0, padx=10, pady=5)
roll_no_entry = Entry(frame, font=("Arial", 12))
roll_no_entry.grid(row=0, column=1, padx=10, pady=5)

Label(frame, text="Name:", bg="#f0f8ff", font=("Arial", 12)).grid(row=0, column=2, padx=10, pady=5)
name_entry = Entry(frame, font=("Arial", 12))
name_entry.grid(row=0, column=3, padx=10, pady=5)

Label(frame, text="Date (DD-MM-YYYY):", bg="#f0f8ff", font=("Arial", 12)).grid(row=1, column=0, padx=10, pady=5)
date_entry = Entry(frame, font=("Arial", 12))
date_entry.grid(row=1, column=1, padx=10, pady=5)

Label(frame, text="Status:", bg="#f0f8ff", font=("Arial", 12)).grid(row=1, column=2, padx=10, pady=5)
status_combo = ttk.Combobox(frame, font=("Arial", 12), state="readonly", values=("Present", "Absent"))
status_combo.grid(row=1, column=3, padx=10, pady=5)

Button(frame, text="Add Record", bg="#4682B4", fg="white", font=("Arial", 12), command=add_record).grid(row=2, column=0, padx=10, pady=10)
Button(frame, text="Delete Record", bg="#B22222", fg="white", font=("Arial", 12), command=delete_record).grid(row=2, column=1, padx=10, pady=10)
Button(frame, text="Clear", bg="#2E8B57", fg="white", font=("Arial", 12), command=clear_fields).grid(row=2, column=2, padx=10, pady=10)

# Table Frame
table_frame = Frame(root, bd=4, relief=RIDGE, bg="white")
table_frame.place(x=20, y=230, width=760, height=250)

scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)
scroll_y = Scrollbar(table_frame, orient=VERTICAL)
attendance_table = ttk.Treeview(table_frame, columns=("id", "roll_no", "name", "date", "status"),
                                xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
scroll_x.pack(side=BOTTOM, fill=X)
scroll_y.pack(side=RIGHT, fill=Y)
scroll_x.config(command=attendance_table.xview)
scroll_y.config(command=attendance_table.yview)

attendance_table.heading("id", text="ID")
attendance_table.heading("roll_no", text="Roll No")
attendance_table.heading("name", text="Name")
attendance_table.heading("date", text="Date")
attendance_table.heading("status", text="Status")

attendance_table['show'] = 'headings'
attendance_table.column("id", width=40)
attendance_table.column("roll_no", width=100)
attendance_table.column("name", width=150)
attendance_table.column("date", width=120)
attendance_table.column("status", width=100)

attendance_table.pack(fill=BOTH, expand=1)
fetch_records()

root.mainloop()