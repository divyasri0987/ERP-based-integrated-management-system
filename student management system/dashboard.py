from tkinter import *
from PIL import Image, ImageTk
from tkinter import messagebox
import subprocess
import sys
import os
import sqlite3

# Dummy class imports (replace with actual implementations)
from course import CourseClass
from student import studentClass
from result import resultClass
from report import reportClass

class StudentManagementSystem:
    def __init__(self):
        self.root = Tk()
        self.root.title("ERP-Based Integrated Student Management System ")
        self.root.geometry("1490x900+0+0")
        self.root.config(bg="#f0f2f5")

        # === Title ===
        title = Label(
            self.root,
            text="ERP-Based Integrated Student Management System",
            font=("goudy old style", 25, "bold"),
            bg="#033054",
            fg="white",
            padx=10,
            compound=LEFT
        )
        title.place(x=0, y=10, relwidth=1, height=50)

        # === Menu Frame ===
        M_Frame = LabelFrame(
            self.root,
            text="Menus",
            font=("times new roman", 15),
            bg="#e6f0ff",
            bd=2,
            relief=RIDGE
        )
        M_Frame.place(x=10, y=70, width=1500, height=180)

        # === Buttons ===
        button_style = {
            "font": ("goudy old style", 15, "bold"),
            "bg": "#0b5377",
            "fg": "white",
            "cursor": "hand2",
            "relief": FLAT,
            "bd": 0,
            "activebackground": "#0e6996",
            "activeforeground": "white"
        }

        Button(M_Frame, text="Course", command=self.add_course, **button_style).place(x=10, y=10, width=150, height=30)
        
        Button(M_Frame, text="Student", command=self.add_student, **button_style).place(x=175, y=10, width=150, height=30)
        
        Button(M_Frame, text="Result", command=self.add_result, **button_style).place(x=340, y=10, width=150, height=30)
        
        Button(M_Frame, text="View Student Result", command=self.add_report, **button_style).place(x=505, y=10, width=200, height=30)
        
        Button(M_Frame, text="Logout", command=self.logout, **button_style).place(x=380, y=90, width=150, height=30)
        
        Button(M_Frame, text="Fee Management", command=self.open_fee, **button_style).place(x=720, y=10, width=150, height=30)

        Button(M_Frame, text="Library Management", command=self.open_library, **button_style).place(x=880, y=10, width=200, height=30)

        Button(M_Frame, text="Hostel Management", command=self.open_hostel, **button_style).place(x=1095, y=10, width=180, height=30)

        Button(M_Frame, text="Transport Management", command=self.open_transport, **button_style).place(x=1290, y=10, width=200, height=30)
        
        Button(M_Frame, text="Timetable Management", command=self.open_timetable, **button_style).place(x=155, y=90, width=210, height=30)
        
        Button(M_Frame, text="Attendance", command=self.open_timetable, **button_style).place(x=10, y=90, width=120, height=30)

        # === Content Window (Image Section) ===
        try:
            self.bg_image = Image.open("image/hhhh.png")
            self.bg_image = self.bg_image.resize((1100, 550), Image.Resampling.LANCZOS)
            self.bg_img = ImageTk.PhotoImage(self.bg_image)
            self.lbl_bg = Label(self.root, image=self.bg_img)
            self.lbl_bg.place(x=250, y=259, width=1100, height=520)

        except Exception as e:
            print("Error loading image:", e)


        # === Footer ===
        footer = Label(
            self.root,
            text="ERP-Based Integrated Student Management System \nContact Us for any Technical Issue: XY*******Z",
            font=("goudy old style", 15),
            bg="#262626",
            fg="white"
        )
        footer.pack(side=BOTTOM, fill=X)

        self.root.mainloop()

    # === Functions for Buttons ===
    def add_course(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = CourseClass(self.new_win)

    def add_student(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = studentClass(self.new_win)

    def add_result(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = resultClass(self.new_win)

    def add_report(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = reportClass(self.new_win)

    def logout(self):
        op = messagebox.askyesno("Confirm", "Do you really want to logout?", parent=self.root)
        if op:
            self.root.destroy()
            os.system("python login.py")

    def open_fee(self):
        self.new_win = Toplevel(self.root)
        from fee import FeeClass
        self.new_obj = FeeClass(self.new_win)

    def open_library(self):
        self.new_win = Toplevel(self.root)
        from library import LibraryClass
        self.new_obj = LibraryClass(self.new_win)

    def open_hostel(self):
        self.new_win = Toplevel(self.root)
        from hostel import HostelClass
        self.new_obj = HostelClass(self.new_win)

    def open_transport(self):
        self.new_win = Toplevel(self.root)
        from transport import TransportClass
        self.new_obj = TransportClass(self.new_win)

    def open_attendence(self):
        self.new_win = Toplevel(self.root)
        from transport import AttendenceClass
        self.new_obj = AttendenceClass(self.new_win)


    def open_timetable(self):
        self.new_win = Toplevel(self.root)
        from timetable import TimetableClass
        self.new_obj = TimetableClass(self.new_win)

# Run the app
if __name__ == "__main__":
    StudentManagementSystem()