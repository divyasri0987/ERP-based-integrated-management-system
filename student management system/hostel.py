import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime

# ---------------- Database Setup ----------------
def connect_db():
    conn = sqlite3.connect("hostel.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS residents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT UNIQUE,
            name TEXT,
            block TEXT,
            room_no TEXT,
            bed_no TEXT,
            phone TEXT,
            admission_date TEXT
        )
    """)
    conn.commit()
    conn.close()

connect_db()

# ---------------- Functions ----------------
def fetch_residents():
    conn = sqlite3.connect("hostel.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM residents")
    rows = cur.fetchall()
    conn.close()
    # clear tree
    for r in tree.get_children():
        tree.delete(r)
    for row in rows:
        tree.insert("", tk.END, values=row)

def clear_fields():
    student_id_var.set("")
    name_var.set("")
    block_var.set("")
    room_var.set("")
    bed_var.set("")
    phone_var.set("")
    admission_var.set("")

def add_resident():
    sid = student_id_var.get().strip()
    name = name_var.get().strip()
    block = block_var.get().strip()
    room = room_var.get().strip()
    bed = bed_var.get().strip()
    phone = phone_var.get().strip()
    adm = admission_var.get().strip()

    if sid == "" or name == "" or block == "" or room == "":
        messagebox.showwarning("Input Error", "Student ID, Name, Block and Room No are required.")
        return

    # default admission date if empty
    if adm == "":
        adm = datetime.now().strftime("%Y-%m-%d")

    try:
        conn = sqlite3.connect("hostel.db")
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO residents(student_id, name, block, room_no, bed_no, phone, admission_date)
            VALUES(?,?,?,?,?,?,?)
        """, (sid, name, block, room, bed, phone, adm))
        conn.commit()
        conn.close()
        fetch_residents()
        clear_fields()
        messagebox.showinfo("Success", "Resident added successfully.")
    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "Student ID already exists. Use unique Student ID.")
    except Exception as e:
        messagebox.showerror("Error", f"Database error: {e}")

def select_resident(event):
    sel = tree.focus()
    if not sel:
        return
    vals = tree.item(sel, "values")
    if vals:
        # vals = (id, student_id, name, block, room_no, bed_no, phone, admission_date)
        student_id_var.set(vals[1])
        name_var.set(vals[2])
        block_var.set(vals[3])
        room_var.set(vals[4])
        bed_var.set(vals[5])
        phone_var.set(vals[6])
        admission_var.set(vals[7])

def delete_resident():
    sel = tree.focus()
    if not sel:
        messagebox.showwarning("Select", "Please select a record to delete.")
        return
    vals = tree.item(sel, "values")
    rid = vals[0]
    confirm = messagebox.askyesno("Confirm Delete", f"Delete resident '{vals[2]}' (Student ID: {vals[1]})?")
    if not confirm:
        return
    try:
        conn = sqlite3.connect("hostel.db")
        cur = conn.cursor()
        cur.execute("DELETE FROM residents WHERE id=?", (rid,))
        conn.commit()
        conn.close()
        fetch_residents()
        clear_fields()
        messagebox.showinfo("Deleted", "Resident deleted successfully.")
    except Exception as e:
        messagebox.showerror("Error", f"Database error: {e}")

def update_resident():
    sel = tree.focus()
    if not sel:
        messagebox.showwarning("Select", "Please select a record to update.")
        return
    vals = tree.item(sel, "values")
    rid = vals[0]
    sid = student_id_var.get().strip()
    name = name_var.get().strip()
    block = block_var.get().strip()
    room = room_var.get().strip()
    bed = bed_var.get().strip()
    phone = phone_var.get().strip()
    adm = admission_var.get().strip()
    if sid == "" or name == "" or block == "" or room == "":
        messagebox.showwarning("Input Error", "Student ID, Name, Block and Room No are required.")
        return
    try:
        conn = sqlite3.connect("hostel.db")
        cur = conn.cursor()
        # check if student_id is being changed to an existing one
        cur.execute("SELECT id FROM residents WHERE student_id=? AND id<>?", (sid, rid))
        conflict = cur.fetchone()
        if conflict:
            messagebox.showerror("Error", "Another record already uses this Student ID.")
            conn.close()
            return

        cur.execute("""
            UPDATE residents
            SET student_id=?, name=?, block=?, room_no=?, bed_no=?, phone=?, admission_date=?
            WHERE id=?
        """, (sid, name, block, room, bed, phone, adm, rid))
        conn.commit()
        conn.close()
        fetch_residents()
        clear_fields()
        messagebox.showinfo("Updated", "Resident updated successfully.")
    except Exception as e:
        messagebox.showerror("Error", f"Database error: {e}")

# ---------------- UI Setup ----------------
root = tk.Tk()
root.title("Hostel Management System (ERP Module)")
root.geometry("900x550")
root.resizable(True, True)
root.config(bg="#f2f2f2")

student_id_var = tk.StringVar()
name_var = tk.StringVar()
block_var = tk.StringVar()
room_var = tk.StringVar()
bed_var = tk.StringVar()
phone_var = tk.StringVar()
admission_var = tk.StringVar()

top_frame = tk.LabelFrame(root, text="Resident Details", padx=10, pady=10, bg="#f2f2f2")
top_frame.pack(fill="x", padx=12, pady=8)

# Row 1
tk.Label(top_frame, text="Student ID:", bg="#f2f2f2").grid(row=0, column=0, padx=6, pady=6, sticky="e")
tk.Entry(top_frame, textvariable=student_id_var, width=20).grid(row=0, column=1, padx=6, pady=6)

tk.Label(top_frame, text="Name:", bg="#f2f2f2").grid(row=0, column=2, padx=6, pady=6, sticky="e")
tk.Entry(top_frame, textvariable=name_var, width=30).grid(row=0, column=3, padx=6, pady=6)

# Row 2
tk.Label(top_frame, text="Block:", bg="#f2f2f2").grid(row=1, column=0, padx=6, pady=6, sticky="e")
tk.Entry(top_frame, textvariable=block_var, width=20).grid(row=1, column=1, padx=6, pady=6)

tk.Label(top_frame, text="Room No:", bg="#f2f2f2").grid(row=1, column=2, padx=6, pady=6, sticky="e")
tk.Entry(top_frame, textvariable=room_var, width=20).grid(row=1, column=3, padx=6, pady=6)

# Row 3
tk.Label(top_frame, text="Bed No:", bg="#f2f2f2").grid(row=2, column=0, padx=6, pady=6, sticky="e")
tk.Entry(top_frame, textvariable=bed_var, width=20).grid(row=2, column=1, padx=6, pady=6)

tk.Label(top_frame, text="Phone:", bg="#f2f2f2").grid(row=2, column=2, padx=6, pady=6, sticky="e")
tk.Entry(top_frame, textvariable=phone_var, width=20).grid(row=2, column=3, padx=6, pady=6)

# Row 4
tk.Label(top_frame, text="Admission Date (YYYY-MM-DD):", bg="#f2f2f2").grid(row=3, column=0, padx=6, pady=6, sticky="e")
tk.Entry(top_frame, textvariable=admission_var, width=20).grid(row=3, column=1, padx=6, pady=6)
tk.Label(top_frame, text="(Leave empty to use today)", bg="#f2f2f2", fg="#555").grid(row=3, column=2, columnspan=2, sticky="w")

# Buttons
btn_frame = tk.Frame(root, bg="#f2f2f2")
btn_frame.pack(fill="x", padx=12)

tk.Button(btn_frame, text="Add Resident", width=14, command=add_resident).pack(side="left", padx=8, pady=8)
tk.Button(btn_frame, text="Update Resident", width=14, command=update_resident).pack(side="left", padx=8)
tk.Button(btn_frame, text="Delete Resident", width=14, command=delete_resident).pack(side="left", padx=8)
tk.Button(btn_frame, text="Clear Fields", width=14, command=clear_fields).pack(side="left", padx=8)
tk.Button(btn_frame, text="Refresh List", width=14, command=fetch_residents).pack(side="left", padx=8)

# Table
table_frame = tk.Frame(root)
table_frame.pack(fill="both", expand=True, padx=12, pady=10)

cols = ("ID", "Student ID", "Name", "Block", "Room No", "Bed No", "Phone", "Admission Date")
tree = ttk.Treeview(table_frame, columns=cols, show="headings")
for c in cols:
    tree.heading(c, text=c)
    # adjust widths a bit
    if c == "Name":
        tree.column(c, width=220)
    elif c == "Phone":
        tree.column(c, width=110)
    else:
        tree.column(c, width=100)

# add vertical scrollbar
vsb = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
tree.configure(yscrollcommand=vsb.set)
vsb.pack(side="right", fill="y")
tree.pack(fill="both", expand=True)
tree.bind("<ButtonRelease-1>", select_resident)

# Initial load
fetch_residents()

root.mainloop()