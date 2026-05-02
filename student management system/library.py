import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# -------------------- Database Setup --------------------
def connect_db():
    conn = sqlite3.connect("library.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS books(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            author TEXT,
            year TEXT,
            isbn TEXT
        )
    """)
    conn.commit()
    conn.close()

connect_db()

# -------------------- Functions --------------------
def fetch_books():
    conn = sqlite3.connect("library.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM books")
    rows = cur.fetchall()
    conn.close()
    for row in tree.get_children():
        tree.delete(row)
    for row in rows:
        tree.insert("", tk.END, values=row)

def add_book():
    if title_var.get() == "" or author_var.get() == "":
        messagebox.showwarning("Input Error", "Please fill all fields")
        return
    conn = sqlite3.connect("library.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO books(title, author, year, isbn) VALUES(?,?,?,?)",
                (title_var.get(), author_var.get(), year_var.get(), isbn_var.get()))
    conn.commit()
    conn.close()
    fetch_books()
    clear_fields()
    messagebox.showinfo("Success", "Book added successfully")

def clear_fields():
    title_var.set("")
    author_var.set("")
    year_var.set("")
    isbn_var.set("")

def select_book(event):
    selected = tree.focus()
    if not selected:
        return
    values = tree.item(selected, "values")
    if values:
        title_var.set(values[1])
        author_var.set(values[2])
        year_var.set(values[3])
        isbn_var.set(values[4])

def delete_book():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Select", "Please select a record to delete")
        return
    values = tree.item(selected, "values")
    conn = sqlite3.connect("library.db")
    cur = conn.cursor()
    cur.execute("DELETE FROM books WHERE id=?", (values[0],))
    conn.commit()
    conn.close()
    fetch_books()
    clear_fields()
    messagebox.showinfo("Deleted", "Book deleted successfully")

def update_book():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Select", "Please select a record to update")
        return
    values = tree.item(selected, "values")
    conn = sqlite3.connect("library.db")
    cur = conn.cursor()
    cur.execute("""
        UPDATE books SET title=?, author=?, year=?, isbn=? WHERE id=?
    """, (title_var.get(), author_var.get(), year_var.get(), isbn_var.get(), values[0]))
    conn.commit()
    conn.close()
    fetch_books()
    clear_fields()
    messagebox.showinfo("Updated", "Book updated successfully")

# -------------------- UI Setup --------------------
root = tk.Tk()
root.title("Library Management System (ERP Module)")
root.geometry("750x500")
root.config(bg="#f5f5f5")

title_var = tk.StringVar()
author_var = tk.StringVar()
year_var = tk.StringVar()
isbn_var = tk.StringVar()

frame = tk.LabelFrame(root, text="Manage Books", bg="#f5f5f5", padx=10, pady=10)
frame.pack(fill="x", padx=10, pady=10)

tk.Label(frame, text="Title:", bg="#f5f5f5").grid(row=0, column=0, padx=5, pady=5)
tk.Entry(frame, textvariable=title_var, width=25).grid(row=0, column=1, padx=5)

tk.Label(frame, text="Author:", bg="#f5f5f5").grid(row=0, column=2, padx=5, pady=5)
tk.Entry(frame, textvariable=author_var, width=25).grid(row=0, column=3, padx=5)

tk.Label(frame, text="Year:", bg="#f5f5f5").grid(row=1, column=0, padx=5, pady=5)
tk.Entry(frame, textvariable=year_var, width=25).grid(row=1, column=1, padx=5)

tk.Label(frame, text="ISBN:", bg="#f5f5f5").grid(row=1, column=2, padx=5, pady=5)
tk.Entry(frame, textvariable=isbn_var, width=25).grid(row=1, column=3, padx=5)

btn_frame = tk.Frame(root, bg="#f5f5f5")
btn_frame.pack(fill="x", pady=5)

tk.Button(btn_frame, text="Add", width=12, command=add_book, bg="#4CAF50", fg="white").pack(side="left", padx=10)
tk.Button(btn_frame, text="Update", width=12, command=update_book, bg="#2196F3", fg="white").pack(side="left", padx=10)
tk.Button(btn_frame, text="Delete", width=12, command=delete_book, bg="#f44336", fg="white").pack(side="left", padx=10)
tk.Button(btn_frame, text="Clear", width=12, command=clear_fields, bg="#9E9E9E", fg="white").pack(side="left", padx=10)

# -------------------- Table --------------------
tree_frame = tk.Frame(root)
tree_frame.pack(fill="both", expand=True, padx=10, pady=10)

columns = ("ID", "Title", "Author", "Year", "ISBN")
tree = ttk.Treeview(tree_frame, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=120)
tree.pack(fill="both", expand=True)
tree.bind("<ButtonRelease-1>", select_book)

fetch_books()
root.mainloop()