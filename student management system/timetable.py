import sqlite3
from tkinter import *
from tkinter import ttk, messagebox

# Database setup
conn = sqlite3.connect('timetable.db')
cursor = conn.cursor()
cursor.execute('''
    CREATE TABLE IF NOT EXISTS timetable (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        class_name TEXT,
        subject TEXT,
        teacher TEXT,
        day TEXT,
        time TEXT
    )
''')
conn.commit()

# Functions
def add_record():
    cls = class_entry.get()
    sub = subject_entry.get()
    teacher = teacher_entry.get()
    day = day_combo.get()
    time_ = time_entry.get()

    if cls == "" or sub == "" or teacher == "" or day == "" or time_ == "":
        messagebox.showwarning("Warning", "All fields are required!")
    else:
        cursor.execute("INSERT INTO timetable (class_name, subject, teacher, day, time) VALUES (?, ?, ?, ?, ?)",
                       (cls, sub, teacher, day, time_))
        conn.commit()
        messagebox.showinfo("Success", "Timetable added successfully!")
        clear_fields()
        fetch_records()

def fetch_records():
    cursor.execute("SELECT * FROM timetable")
    rows = cursor.fetchall()
    timetable_table.delete(*timetable_table.get_children())
    for row in rows:
        timetable_table.insert("", END, values=row)

def delete_record():
    selected = timetable_table.focus()
    if selected == "":
        messagebox.showwarning("Warning", "Please select a record to delete")
        return
    data = timetable_table.item(selected)
    id = data['values'][0]
    cursor.execute("DELETE FROM timetable WHERE id=?", (id,))
    conn.commit()
    messagebox.showinfo("Deleted", "Record deleted successfully!")
    fetch_records()

def clear_fields():
    class_entry.delete(0, END)
    subject_entry.delete(0, END)
    teacher_entry.delete(0, END)
    day_combo.set("")
    time_entry.delete(0, END)

# GUI setup
root = Tk()
root.title("Timetable Management System")
root.geometry("850x500")
root.config(bg="#f5f5f5")

title = Label(root, text="Timetable Management System", font=("Arial", 20, "bold"), bg="#4682B4", fg="white")
title.pack(side=TOP, fill=X)

frame = Frame(root, bg="#f5f5f5")
frame.place(x=20, y=60, width=800, height=150)

Label(frame, text="Class:", bg="#f5f5f5", font=("Arial", 12)).grid(row=0, column=0, padx=10, pady=5)
class_entry = Entry(frame, font=("Arial", 12))
class_entry.grid(row=0, column=1, padx=10, pady=5)

Label(frame, text="Subject:", bg="#f5f5f5", font=("Arial", 12)).grid(row=0, column=2, padx=10, pady=5)
subject_entry = Entry(frame, font=("Arial", 12))
subject_entry.grid(row=0, column=3, padx=10, pady=5)

Label(frame, text="Teacher:", bg="#f5f5f5", font=("Arial", 12)).grid(row=1, column=0, padx=10, pady=5)
teacher_entry = Entry(frame, font=("Arial", 12))
teacher_entry.grid(row=1, column=1, padx=10, pady=5)

Label(frame, text="Day:", bg="#f5f5f5", font=("Arial", 12)).grid(row=1, column=2, padx=10, pady=5)
day_combo = ttk.Combobox(frame, font=("Arial", 12), state="readonly",
                         values=("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"))
day_combo.grid(row=1, column=3, padx=10, pady=5)

Label(frame, text="Time:", bg="#f5f5f5", font=("Arial", 12)).grid(row=2, column=0, padx=10, pady=5)
time_entry = Entry(frame, font=("Arial", 12))
time_entry.grid(row=2, column=1, padx=10, pady=5)

Button(frame, text="Add", bg="#4682B4", fg="white", font=("Arial", 12), command=add_record).grid(row=3, column=0, padx=10, pady=10)
Button(frame, text="Delete", bg="#B22222", fg="white", font=("Arial", 12), command=delete_record).grid(row=3, column=1, padx=10, pady=10)
Button(frame, text="Clear", bg="#2E8B57", fg="white", font=("Arial", 12), command=clear_fields).grid(row=3, column=2, padx=10, pady=10)

# Table Frame
table_frame = Frame(root, bd=4, relief=RIDGE, bg="white")
table_frame.place(x=20, y=230, width=800, height=250)

scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)
scroll_y = Scrollbar(table_frame, orient=VERTICAL)
timetable_table = ttk.Treeview(table_frame, columns=("id", "class_name", "subject", "teacher", "day", "time"),
                               xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
scroll_x.pack(side=BOTTOM, fill=X)
scroll_y.pack(side=RIGHT, fill=Y)
scroll_x.config(command=timetable_table.xview)
scroll_y.config(command=timetable_table.yview)

timetable_table.heading("id", text="ID")
timetable_table.heading("class_name", text="Class")
timetable_table.heading("subject", text="Subject")
timetable_table.heading("teacher", text="Teacher")
timetable_table.heading("day", text="Day")
timetable_table.heading("time", text="Time")

timetable_table['show'] = 'headings'
timetable_table.column("id", width=40)
timetable_table.column("class_name", width=100)
timetable_table.column("subject", width=150)
timetable_table.column("teacher", width=150)
timetable_table.column("day", width=100)
timetable_table.column("time", width=120)

timetable_table.pack(fill=BOTH, expand=1)
fetch_records()

root.mainloop()