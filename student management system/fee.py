import sqlite3
from tkinter import *
from tkinter import messagebox, ttk

# ------------------- Database Setup -------------------
con = sqlite3.connect("student_result.db")
cur = con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS fees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    roll_no TEXT UNIQUE,
    name TEXT,
    course TEXT,
    total_fee REAL,
    paid_fee REAL,
    pending_fee REAL,
    status TEXT
)
""")
con.commit()

# ------------------- Main Window -------------------
root = Tk()
root.title("Fee Management System")

# Start maximized (Windows)
try:
    root.state("zoomed")
except:
    root.attributes("-fullscreen", True)  # Mac/Linux fallback

root.config(bg="#f0f0f0")

# ------------------- Variables -------------------
roll_no_var = StringVar()
name_var = StringVar()
course_var = StringVar()
total_fee_var = StringVar()
paid_fee_var = StringVar()

# ------------------- Functions -------------------
def add_fee():
    if roll_no_var.get() == "" or name_var.get() == "" or course_var.get() == "":
        messagebox.showerror("Error", "All fields are required")
    else:
        try:
            pending = float(total_fee_var.get()) - float(paid_fee_var.get())
            status = "Paid" if pending == 0 else "Pending"
            cur.execute("INSERT INTO fees (roll_no, name, course, total_fee, paid_fee, pending_fee, status) VALUES (?,?,?,?,?,?,?)",
                        (roll_no_var.get(), name_var.get(), course_var.get(),
                         float(total_fee_var.get()), float(paid_fee_var.get()), pending, status))
            con.commit()
            messagebox.showinfo("Success", "Fee Record Added Successfully")
            fetch_data()
            clear()
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "Roll No already exists. Use Update instead.")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add record\n{str(e)}")

def fetch_data():
    cur.execute("SELECT * FROM fees")
    rows = cur.fetchall()
    fee_table.delete(*fee_table.get_children())
    for row in rows:
        fee_table.insert("", END, values=row)

def clear():
    roll_no_var.set("")
    name_var.set("")
    course_var.set("")
    total_fee_var.set("")
    paid_fee_var.set("")

def get_cursor(ev):
    cursor_row = fee_table.focus()
    content = fee_table.item(cursor_row)
    row = content['values']
    if row:
        roll_no_var.set(row[1])
        name_var.set(row[2])
        course_var.set(row[3])
        total_fee_var.set(row[4])
        paid_fee_var.set(row[5])

def delete_fee():
    if roll_no_var.get() == "":
        messagebox.showerror("Error", "Select a record to delete")
        return
    confirm = messagebox.askyesno("Confirm", "Are you sure you want to delete this record?")
    if confirm:
        cur.execute("DELETE FROM fees WHERE roll_no=?", (roll_no_var.get(),))
        con.commit()
        fetch_data()
        clear()
        messagebox.showinfo("Deleted", "Record Deleted Successfully")

def update_fee():
    if roll_no_var.get() == "" or name_var.get() == "" or course_var.get() == "":
        messagebox.showerror("Error", "All fields are required")
    else:
        try:
            pending = float(total_fee_var.get()) - float(paid_fee_var.get())
            status = "Paid" if pending == 0 else "Pending"
            cur.execute("""
            UPDATE fees SET name=?, course=?, total_fee=?, paid_fee=?, pending_fee=?, status=?
            WHERE roll_no=?
            """, (
                name_var.get(), course_var.get(), float(total_fee_var.get()),
                float(paid_fee_var.get()), pending, status, roll_no_var.get()
            ))
            con.commit()
            fetch_data()
            messagebox.showinfo("Updated", "Fee record updated successfully")
            clear()
        except Exception as e:
            messagebox.showerror("Error", f"Something went wrong:\n{str(e)}")

# ------------------- Input Frame -------------------
frame1 = Frame(root, bd=4, relief=RIDGE, bg="#e0f0f5")
frame1.place(x=10, y=10, width=500, height=580)

title = Label(frame1, text="Manage Fees", bg="#e0f0f5", font=("Arial", 20, "bold"))
title.grid(row=0, columnspan=2, pady=10)

Label(frame1, text="Roll No", bg="#e0f0f5", font=("Arial", 12)).grid(row=1, column=0, pady=10, padx=10, sticky="w")
Entry(frame1, textvariable=roll_no_var).grid(row=1, column=1, pady=10, padx=10, sticky="w")

Label(frame1, text="Name", bg="#e0f0f5", font=("Arial", 12)).grid(row=2, column=0, pady=10, padx=10, sticky="w")
Entry(frame1, textvariable=name_var).grid(row=2, column=1, pady=10, padx=10, sticky="w")

Label(frame1, text="Course", bg="#e0f0f5", font=("Arial", 12)).grid(row=3, column=0, pady=10, padx=10, sticky="w")
Entry(frame1, textvariable=course_var).grid(row=3, column=1, pady=10, padx=10, sticky="w")

Label(frame1, text="Total Fee", bg="#e0f0f5", font=("Arial", 12)).grid(row=4, column=0, pady=10, padx=10, sticky="w")
Entry(frame1, textvariable=total_fee_var).grid(row=4, column=1, pady=10, padx=10, sticky="w")

Label(frame1, text="Paid Fee", bg="#e0f0f5", font=("Arial", 12)).grid(row=5, column=0, pady=10, padx=10, sticky="w")
Entry(frame1, textvariable=paid_fee_var).grid(row=5, column=1, pady=10, padx=10, sticky="w")

# ------------------- Buttons -------------------
btn_frame = Frame(frame1, bg="#e0f0f5")
btn_frame.place(x=10, y=300, width=380)

Button(btn_frame, text="Add", width=10, command=add_fee).grid(row=0, column=0, padx=10, pady=10)
Button(btn_frame, text="Delete", width=10, command=delete_fee).grid(row=0, column=1, padx=10, pady=10)
Button(btn_frame, text="Clear", width=10, command=clear).grid(row=0, column=2, padx=10, pady=10)
Button(btn_frame, text="Update", width=10, command=update_fee).grid(row=1, column=1, padx=10, pady=10)

# ------------------- Table Frame -------------------
frame2 = Frame(root, bd=4, relief=RIDGE, bg="lightgray")
frame2.place(x=520, y=10, width=900, height=580)

scroll_x = Scrollbar(frame2, orient=HORIZONTAL)
scroll_y = Scrollbar(frame2, orient=VERTICAL)

fee_table = ttk.Treeview(
    frame2,
    columns=("id", "roll", "name", "course", "total", "paid", "pending", "status"),
    xscrollcommand=scroll_x.set,
    yscrollcommand=scroll_y.set
)

scroll_x.pack(side=BOTTOM, fill=X)
scroll_y.pack(side=RIGHT, fill=Y)
scroll_x.config(command=fee_table.xview)
scroll_y.config(command=fee_table.yview)

for col, width in zip(("id","roll","name","course","total","paid","pending","status"),
                      (50,80,150,120,100,100,100,100)):
    fee_table.heading(col, text=col.capitalize())
    fee_table.column(col, width=width)

fee_table['show'] = 'headings'
fee_table.pack(fill=BOTH, expand=1)
fee_table.bind("<ButtonRelease-1>", get_cursor)

fetch_data()  # Load initial data

# ------------------- Run Tkinter -------------------
root.mainloop()