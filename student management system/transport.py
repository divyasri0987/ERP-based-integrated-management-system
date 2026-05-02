import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# ---------------- Database Setup ----------------
def connect_db():
    conn = sqlite3.connect("transport.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS transport (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT,
            name TEXT,
            route TEXT,
            vehicle_no TEXT,
            driver_name TEXT,
            contact TEXT,
            fee_status TEXT
        )
    """)
    conn.commit()
    conn.close()

connect_db()

# ---------------- Functions ----------------
def fetch_data():
    conn = sqlite3.connect("transport.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM transport")
    rows = cur.fetchall()
    conn.close()
    tree.delete(*tree.get_children())
    for row in rows:
        tree.insert("", tk.END, values=row)

def clear_fields():
    student_id_var.set("")
    name_var.set("")
    route_var.set("")
    vehicle_var.set("")
    driver_var.set("")
    contact_var.set("")
    fee_var.set("")

def add_record():
    if student_id_var.get() == "" or name_var.get() == "" or route_var.get() == "":
        messagebox.showwarning("Input Error", "Please fill all required fields (Student ID, Name, Route).")
        return

    conn = sqlite3.connect("transport.db")
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO transport(student_id, name, route, vehicle_no, driver_name, contact, fee_status)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        student_id_var.get(),
        name_var.get(),
        route_var.get(),
        vehicle_var.get(),
        driver_var.get(),
        contact_var.get(),
        fee_var.get()
    ))
    conn.commit()
    conn.close()
    fetch_data()
    clear_fields()
    messagebox.showinfo("Success", "Transport record added successfully.")

def select_record(event):
    selected = tree.focus()
    if not selected:
        return
    values = tree.item(selected, "values")
    if values:
        student_id_var.set(values[1])
        name_var.set(values[2])
        route_var.set(values[3])
        vehicle_var.set(values[4])
        driver_var.set(values[5])
        contact_var.set(values[6])
        fee_var.set(values[7])

def delete_record():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Select", "Please select a record to delete.")
        return
    values = tree.item(selected, "values")
    confirm = messagebox.askyesno("Confirm", f"Delete transport record for {values[2]}?")
    if confirm:
        conn = sqlite3.connect("transport.db")
        cur = conn.cursor()
        cur.execute("DELETE FROM transport WHERE id=?", (values[0],))
        conn.commit()
        conn.close()
        fetch_data()
        clear_fields()
        messagebox.showinfo("Deleted", "Record deleted successfully.")

def update_record():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Select", "Please select a record to update.")
        return
    values = tree.item(selected, "values")
    conn = sqlite3.connect("transport.db")
    cur = conn.cursor()
    cur.execute("""
        UPDATE transport
        SET student_id=?, name=?, route=?, vehicle_no=?, driver_name=?, contact=?, fee_status=?
        WHERE id=?
    """, (
        student_id_var.get(),
        name_var.get(),
        route_var.get(),
        vehicle_var.get(),
        driver_var.get(),
        contact_var.get(),
        fee_var.get(),
        values[0]
    ))
    conn.commit()
    conn.close()
    fetch_data()
    clear_fields()
    messagebox.showinfo("Updated", "Record updated successfully.")

# ---------------- UI Setup ----------------
root = tk.Tk()
root.title("Transport Management System (ERP Module)")
root.geometry("900x550")
root.config(bg="#f8f8f8")

student_id_var = tk.StringVar()
name_var = tk.StringVar()
route_var = tk.StringVar()
vehicle_var = tk.StringVar()
driver_var = tk.StringVar()
contact_var = tk.StringVar()
fee_var = tk.StringVar()

# ------- Top Frame -------
frame = tk.LabelFrame(root, text="Transport Details", bg="#f8f8f8", padx=10, pady=10)
frame.pack(fill="x", padx=10, pady=8)

tk.Label(frame, text="Student ID:", bg="#f8f8f8").grid(row=0, column=0, padx=5, pady=5, sticky="e")
tk.Entry(frame, textvariable=student_id_var, width=20).grid(row=0, column=1, padx=5)

tk.Label(frame, text="Name:", bg="#f8f8f8").grid(row=0, column=2, padx=5, pady=5, sticky="e")
tk.Entry(frame, textvariable=name_var, width=25).grid(row=0, column=3, padx=5)

tk.Label(frame, text="Route:", bg="#f8f8f8").grid(row=1, column=0, padx=5, pady=5, sticky="e")
tk.Entry(frame, textvariable=route_var, width=20).grid(row=1, column=1, padx=5)

tk.Label(frame, text="Vehicle No:", bg="#f8f8f8").grid(row=1, column=2, padx=5, pady=5, sticky="e")
tk.Entry(frame, textvariable=vehicle_var, width=25).grid(row=1, column=3, padx=5)

tk.Label(frame, text="Driver Name:", bg="#f8f8f8").grid(row=2, column=0, padx=5, pady=5, sticky="e")
tk.Entry(frame, textvariable=driver_var, width=20).grid(row=2, column=1, padx=5)

tk.Label(frame, text="Driver Contact:", bg="#f8f8f8").grid(row=2, column=2, padx=5, pady=5, sticky="e")
tk.Entry(frame, textvariable=contact_var, width=25).grid(row=2, column=3, padx=5)

tk.Label(frame, text="Fee Status:", bg="#f8f8f8").grid(row=3, column=0, padx=5, pady=5, sticky="e")
fee_dropdown = ttk.Combobox(frame, textvariable=fee_var, width=18, values=("Paid", "Unpaid", "Pending"))
fee_dropdown.grid(row=3, column=1, padx=5)
fee_dropdown.set("Unpaid")

# ------- Buttons -------
btn_frame = tk.Frame(root, bg="#f8f8f8")
btn_frame.pack(fill="x", padx=10, pady=5)

tk.Button(btn_frame, text="Add", width=12, command=add_record, bg="#4CAF50", fg="white").pack(side="left", padx=8)
tk.Button(btn_frame, text="Update", width=12, command=update_record, bg="#2196F3", fg="white").pack(side="left", padx=8)
tk.Button(btn_frame, text="Delete", width=12, command=delete_record, bg="#f44336", fg="white").pack(side="left", padx=8)
tk.Button(btn_frame, text="Clear", width=12, command=clear_fields, bg="#9E9E9E", fg="white").pack(side="left", padx=8)
tk.Button(btn_frame, text="Refresh", width=12, command=fetch_data, bg="#607D8B", fg="white").pack(side="left", padx=8)

# ------- Table -------
table_frame = tk.Frame(root)
table_frame.pack(fill="both", expand=True, padx=10, pady=10)

columns = ("ID", "Student ID", "Name", "Route", "Vehicle No", "Driver Name", "Contact", "Fee Status")
tree = ttk.Treeview(table_frame, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)
    if col == "Name":
        tree.column(col, width=160)
    else:
        tree.column(col, width=110)

scroll_y = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
tree.configure(yscrollcommand=scroll_y.set)
scroll_y.pack(side="right", fill="y")
tree.pack(fill="both", expand=True)

tree.bind("<ButtonRelease-1>", select_record)

# Load data initially
fetch_data()

root.mainloop()