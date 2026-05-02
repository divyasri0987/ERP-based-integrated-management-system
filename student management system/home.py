# home_page.py
from tkinter import *
from tkinter import messagebox
from login import Login   # 

class HomePage:
    def __init__(self, root):
        self.root = root
        self.root.title("ERP-Based Student Management System - Home Page")
        self.root.geometry("900x600")
        self.root.config(bg="#0b2f56")  # Dark Blue Background

        # ====== Header Section ======
        header = Frame(self.root, bg="#0b2f56", height=60)
        header.pack(fill=X)

        title = Label(header, text="ERP-Based Student Management System",
                      font=("Arial", 20, "bold"), bg="#0b2f56", fg="white")
        title.pack(pady=10)

        # ====== Welcome Text ======
        welcome_lbl = Label(self.root, text="Welcome",
                            font=("Arial", 18, "bold"), bg="#0b2f56", fg="white")
        welcome_lbl.pack(pady=30)

        sub_lbl = Label(self.root, text="Please select your login type",
                        font=("Arial", 14), bg="#0b2f56", fg="lightgray")
        sub_lbl.pack(pady=5)

        # ====== Login Buttons ======
        btn_frame = Frame(self.root, bg="#0b2f56")
        btn_frame.pack(pady=40)

        admin_btn = Button(btn_frame, text="Admin Login", width=20, height=2,
                           bg="orange", fg="white", font=("Arial", 14, "bold"),
                           cursor="hand2", command=self.admin_login)
        admin_btn.grid(row=0, column=0, padx=30, pady=20)

        teacher_btn = Button(btn_frame, text="Teacher Login", width=20, height=2,
                             bg="green", fg="white", font=("Arial", 14, "bold"),
                             cursor="hand2", command=self.teacher_login)
        teacher_btn.grid(row=0, column=1, padx=30, pady=20)

        student_btn = Button(btn_frame, text="Student Login", width=20, height=2,
                             bg="blue", fg="white", font=("Arial", 14, "bold"),
                             cursor="hand2", command=self.student_login)
        student_btn.grid(row=1, column=0, columnspan=2, pady=20)

        # ====== Footer ======
        footer = Label(self.root, text="© 2025 Student Management System Pvt Ltd | Contact: info@ERPbasedSMS.com",
                       font=("Arial", 10, "bold"), bg="#0b2f56", fg="white")
        footer.pack(side=BOTTOM, fill=X, pady=10)

    # ===== Functions for login buttons =====
    def admin_login(self):
        self.root.destroy()   # 👈 Home Page close karo
        root2 = Tk()
        Login(root2)          # 👈 Login page open karo
        root2.mainloop()

    def teacher_login(self):
        messagebox.showinfo("Teacher Login", "Redirecting to Teacher Login Page...")

    def student_login(self):
        messagebox.showinfo("Student Login", "Redirecting to Student Login Page...")


# Run App
if __name__ == "__main__":
    root = Tk()
    obj = HomePage(root)
    root.mainloop()
