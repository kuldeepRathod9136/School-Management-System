import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import date

# ==========================================================
# DATABASE
# ==========================================================

conn = sqlite3.connect("school_management.db")
cur = conn.cursor()

# Students
cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    roll TEXT UNIQUE,
    name TEXT,
    gender TEXT,
    dob TEXT,
    class_name TEXT,
    section TEXT,
    father TEXT,
    mother TEXT,
    phone TEXT,
    email TEXT,
    address TEXT
)
""")

# Teachers
cur.execute("""
CREATE TABLE IF NOT EXISTS teachers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    teacher_id TEXT UNIQUE,
    name TEXT,
    gender TEXT,
    subject TEXT,
    qualification TEXT,
    experience TEXT,
    phone TEXT,
    email TEXT,
    salary TEXT,
    joining_date TEXT,
    address TEXT
)
""")

# Fees
cur.execute("""
CREATE TABLE IF NOT EXISTS fees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    roll TEXT,
    total_fee REAL,
    paid_fee REAL,
    pending_fee REAL,
    payment_date TEXT,
    status TEXT
)
""")

# Attendance
cur.execute("""
CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    roll TEXT,
    att_date TEXT,
    status TEXT
)
""")

# Marks
cur.execute("""
CREATE TABLE IF NOT EXISTS marks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    roll TEXT,
    exam TEXT,
    subject TEXT,
    marks REAL
)
""")

# Library
cur.execute("""
CREATE TABLE IF NOT EXISTS library (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    book_id TEXT UNIQUE,
    book_name TEXT,
    author TEXT,
    quantity INTEGER
)
""")

# Transport
cur.execute("""
CREATE TABLE IF NOT EXISTS transport (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    roll TEXT,
    bus_no TEXT,
    route TEXT,
    pickup TEXT,
    fee REAL
)
""")

# Notices
cur.execute("""
CREATE TABLE IF NOT EXISTS notices (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    message TEXT,
    notice_date TEXT
)
""")

# Staff
cur.execute("""
CREATE TABLE IF NOT EXISTS staff (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    staff_id TEXT UNIQUE,
    name TEXT,
    position TEXT,
    phone TEXT,
    salary TEXT
)
""")

conn.commit()


# ==========================================================
# MAIN WINDOW
# ==========================================================

root = tk.Tk()
root.title("School Management System")
root.geometry("1250x720")
root.configure(bg="#eef2f7")


# ==========================================================
# COLORS
# ==========================================================

SIDEBAR = "#172554"
BLUE = "#2563eb"
GREEN = "#16a34a"
RED = "#dc2626"
ORANGE = "#ea580c"
PURPLE = "#7c3aed"
CYAN = "#0891b2"
BG = "#eef2f7"


# ==========================================================
# LOGIN PAGE
# ==========================================================

def login_page():

    for widget in root.winfo_children():
        widget.destroy()

    root.geometry("500x550")
    root.title("School Management System - Login")
    root.configure(bg="#172554")

    # Main login box
    login_box = tk.Frame(
        root,
        bg="white",
        width=380,
        height=450
    )

    login_box.place(
        relx=0.5,
        rely=0.5,
        anchor="center"
    )

    login_box.pack_propagate(False)

    # School logo/title
    tk.Label(
        login_box,
        text="🏫",
        font=("Arial", 45),
        bg="white"
    ).pack(pady=(25, 5))

    tk.Label(
        login_box,
        text="SCHOOL MANAGEMENT",
        font=("Arial", 19, "bold"),
        bg="white",
        fg="#172554"
    ).pack()

    tk.Label(
        login_box,
        text="ADMIN LOGIN",
        font=("Arial", 12),
        bg="white",
        fg="#64748b"
    ).pack(pady=(5, 25))

    # Username
    tk.Label(
        login_box,
        text="Username",
        font=("Arial", 11, "bold"),
        bg="white",
        fg="#334155"
    ).pack(anchor="w", padx=45)

    username = tk.Entry(
        login_box,
        font=("Arial", 12),
        width=28
    )

    username.pack(
        padx=45,
        pady=(5, 15),
        ipady=5
    )

    # Password
    tk.Label(
        login_box,
        text="Password",
        font=("Arial", 11, "bold"),
        bg="white",
        fg="#334155"
    ).pack(anchor="w", padx=45)

    password = tk.Entry(
        login_box,
        font=("Arial", 12),
        width=28,
        show="*"
    )

    password.pack(
        padx=45,
        pady=(5, 20),
        ipady=5
    )

    def login():

        user = username.get()
        pwd = password.get()

        # Default login
        if user == "kuldeep" and pwd == "0987654321":

            messagebox.showinfo(
                "Login Successful",
                "Welcome to School Management System!"
            )

            main_application()

        else:

            messagebox.showerror(
                "Login Failed",
                "Invalid Username or Password!"
            )

            password.delete(0, tk.END)

    tk.Button(
        login_box,
        text="LOGIN",
        command=login,
        bg="#2563eb",
        fg="white",
        activebackground="#1d4ed8",
        activeforeground="white",
        font=("Arial", 12, "bold"),
        width=25,
        pady=10,
        relief="flat",
        cursor="hand2"
    ).pack(pady=5)

    tk.Label(
        login_box,
        text="Default Login: admin / admin123",
        font=("Arial", 9),
        bg="white",
        fg="#64748b"
    ).pack(pady=15)

    username.focus()


# ==========================================================
# COMMON FUNCTIONS
# ==========================================================

def clear_content():

    for widget in content.winfo_children():
        widget.destroy()


def title(text):

    tk.Label(
        content,
        text=text,
        font=("Arial", 24, "bold"),
        bg=BG,
        fg="#172554"
    ).pack(pady=15)


def entry(parent, label, row, col=0):

    tk.Label(
        parent,
        text=label,
        bg=BG,
        font=("Arial", 11)
    ).grid(
        row=row,
        column=col,
        padx=10,
        pady=7,
        sticky="w"
    )

    e = tk.Entry(
        parent,
        width=25,
        font=("Arial", 11)
    )

    e.grid(
        row=row,
        column=col + 1,
        padx=10,
        pady=7
    )

    return e


def button(parent, text, command, color=BLUE):

    return tk.Button(
        parent,
        text=text,
        command=command,
        bg=color,
        fg="white",
        activebackground=color,
        activeforeground="white",
        font=("Arial", 11, "bold"),
        width=18,
        pady=6,
        relief="flat",
        cursor="hand2"
    )


# ==========================================================
# DASHBOARD
# ==========================================================

def dashboard():

    clear_content()
    title("School Management Dashboard")

    cur.execute("SELECT COUNT(*) FROM students")
    students = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM teachers")
    teachers = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM library")
    books = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM staff")
    staff_count = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM fees WHERE status='Paid'")
    paid = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM fees WHERE status!='Paid'")
    pending = cur.fetchone()[0]

    cards = [
        ("Students", students, BLUE),
        ("Teachers", teachers, GREEN),
        ("Library Books", books, PURPLE),
        ("Staff", staff_count, ORANGE),
        ("Fees Paid", paid, CYAN),
        ("Fees Pending", pending, RED)
    ]

    frame = tk.Frame(content, bg=BG)
    frame.pack(pady=25)

    for i, (name, value, color) in enumerate(cards):

        card = tk.Frame(
            frame,
            bg=color,
            width=190,
            height=120
        )

        card.grid(
            row=i // 3,
            column=i % 3,
            padx=15,
            pady=15
        )

        card.pack_propagate(False)

        tk.Label(
            card,
            text=name,
            font=("Arial", 14, "bold"),
            bg=color,
            fg="white"
        ).pack(pady=15)

        tk.Label(
            card,
            text=str(value),
            font=("Arial", 28, "bold"),
            bg=color,
            fg="white"
        ).pack()


# ==========================================================
# STUDENT MANAGEMENT
# ==========================================================

def student_page():

    clear_content()
    title("Student Management")

    form = tk.Frame(content, bg=BG)
    form.pack()

    roll = entry(form, "Roll Number", 0)
    name = entry(form, "Student Name", 1)
    gender = entry(form, "Gender", 2)
    dob = entry(form, "Date of Birth", 3)
    class_name = entry(form, "Class", 4)
    section = entry(form, "Section", 5)

    father = entry(form, "Father Name", 0, 2)
    mother = entry(form, "Mother Name", 1, 2)
    phone = entry(form, "Parent Phone", 2, 2)
    email = entry(form, "Email", 3, 2)
    address = entry(form, "Address", 4, 2)

    def add_student():

        if roll.get() == "" or name.get() == "":
            messagebox.showwarning(
                "Warning",
                "Roll Number and Name are required!"
            )
            return

        try:

            cur.execute("""
            INSERT INTO students
            (roll,name,gender,dob,class_name,section,
             father,mother,phone,email,address)
            VALUES (?,?,?,?,?,?,?,?,?,?,?)
            """, (
                roll.get(),
                name.get(),
                gender.get(),
                dob.get(),
                class_name.get(),
                section.get(),
                father.get(),
                mother.get(),
                phone.get(),
                email.get(),
                address.get()
            ))

            conn.commit()

            messagebox.showinfo(
                "Success",
                "Student added successfully!"
            )

            student_page()

        except sqlite3.IntegrityError:

            messagebox.showerror(
                "Error",
                "Roll number already exists!"
            )

    button(
        content,
        "Add Student",
        add_student,
        BLUE
    ).pack(pady=12)

    table = ttk.Treeview(
        content,
        columns=(
            "Roll",
            "Name",
            "Class",
            "Section",
            "Father",
            "Phone"
        ),
        show="headings"
    )

    for col in (
        "Roll",
        "Name",
        "Class",
        "Section",
        "Father",
        "Phone"
    ):

        table.heading(col, text=col)
        table.column(col, width=140)

    table.pack(
        fill="both",
        expand=True,
        padx=20
    )

    cur.execute("""
    SELECT roll,name,class_name,
           section,father,phone
    FROM students
    """)

    for row in cur.fetchall():
        table.insert("", "end", values=row)


# ==========================================================
# TEACHER MANAGEMENT
# ==========================================================

def teacher_page():

    clear_content()
    title("Teacher Management")

    form = tk.Frame(content, bg=BG)
    form.pack()

    teacher_id = entry(form, "Teacher ID", 0)
    name = entry(form, "Teacher Name", 1)
    gender = entry(form, "Gender", 2)
    subject = entry(form, "Subject", 3)
    qualification = entry(form, "Qualification", 4)
    experience = entry(form, "Experience", 5)

    phone = entry(form, "Phone", 0, 2)
    email = entry(form, "Email", 1, 2)
    salary = entry(form, "Salary", 2, 2)
    joining_date = entry(form, "Joining Date", 3, 2)
    address = entry(form, "Address", 4, 2)

    def add_teacher():

        if teacher_id.get() == "" or name.get() == "":
            messagebox.showwarning(
                "Warning",
                "Teacher ID and Name are required!"
            )
            return

        try:

            cur.execute("""
            INSERT INTO teachers
            (teacher_id,name,gender,subject,qualification,
             experience,phone,email,salary,joining_date,address)
            VALUES (?,?,?,?,?,?,?,?,?,?,?)
            """, (
                teacher_id.get(),
                name.get(),
                gender.get(),
                subject.get(),
                qualification.get(),
                experience.get(),
                phone.get(),
                email.get(),
                salary.get(),
                joining_date.get(),
                address.get()
            ))

            conn.commit()

            messagebox.showinfo(
                "Success",
                "Teacher added successfully!"
            )

            teacher_page()

        except sqlite3.IntegrityError:

            messagebox.showerror(
                "Error",
                "Teacher ID already exists!"
            )

    button(
        content,
        "Add Teacher",
        add_teacher,
        GREEN
    ).pack(pady=12)

    table = ttk.Treeview(
        content,
        columns=(
            "ID",
            "Name",
            "Subject",
            "Qualification",
            "Experience",
            "Phone"
        ),
        show="headings"
    )

    for col in (
        "ID",
        "Name",
        "Subject",
        "Qualification",
        "Experience",
        "Phone"
    ):

        table.heading(col, text=col)
        table.column(col, width=145)

    table.pack(
        fill="both",
        expand=True,
        padx=20
    )

    cur.execute("""
    SELECT teacher_id,name,subject,
           qualification,experience,phone
    FROM teachers
    """)

    for row in cur.fetchall():
        table.insert("", "end", values=row)


# ==========================================================
# FEES
# ==========================================================

def fee_page():

    clear_content()
    title("Student Fee Management")

    form = tk.Frame(content, bg=BG)
    form.pack()

    roll = entry(form, "Roll Number", 0)
    total = entry(form, "Total Fee", 1)
    paid = entry(form, "Paid Amount", 2)
    payment_date = entry(form, "Payment Date", 3)

    payment_date.insert(0, str(date.today()))

    def save_fee():

        try:

            total_fee = float(total.get())
            paid_fee = float(paid.get())

            pending_fee = total_fee - paid_fee

            if paid_fee <= 0:
                status = "Pending"
            elif paid_fee < total_fee:
                status = "Partial"
            else:
                status = "Paid"

            cur.execute("""
            INSERT INTO fees
            (roll,total_fee,paid_fee,pending_fee,
             payment_date,status)
            VALUES (?,?,?,?,?,?)
            """, (
                roll.get(),
                total_fee,
                paid_fee,
                pending_fee,
                payment_date.get(),
                status
            ))

            conn.commit()

            messagebox.showinfo(
                "Fee Saved",
                f"Total Fee : ₹{total_fee}\n"
                f"Paid      : ₹{paid_fee}\n"
                f"Pending   : ₹{pending_fee}\n"
                f"Status    : {status}"
            )

            fee_page()

        except ValueError:

            messagebox.showerror(
                "Error",
                "Enter valid fee amounts!"
            )

    button(
        content,
        "Save Fee",
        save_fee,
        RED
    ).pack(pady=10)

    report = tk.Frame(content, bg=BG)
    report.pack(pady=5)

    def paid_students():

        cur.execute("""
        SELECT f.roll,s.name,
               f.total_fee,f.paid_fee,
               f.pending_fee,f.status
        FROM fees f
        LEFT JOIN students s
        ON f.roll=s.roll
        WHERE f.status='Paid'
        """)

        fee_report(
            "PAID STUDENTS",
            cur.fetchall(),
            GREEN
        )

    def pending_students():

        cur.execute("""
        SELECT f.roll,s.name,
               f.total_fee,f.paid_fee,
               f.pending_fee,f.status
        FROM fees f
        LEFT JOIN students s
        ON f.roll=s.roll
        WHERE f.status!='Paid'
        """)

        fee_report(
            "PENDING / PARTIAL STUDENTS",
            cur.fetchall(),
            RED
        )

    button(
        report,
        "Paid Students",
        paid_students,
        GREEN
    ).pack(side="left", padx=5)

    button(
        report,
        "Pending Students",
        pending_students,
        RED
    ).pack(side="left", padx=5)

    table = ttk.Treeview(
        content,
        columns=(
            "Roll",
            "Name",
            "Total",
            "Paid",
            "Pending",
            "Date",
            "Status"
        ),
        show="headings"
    )

    for col in (
        "Roll",
        "Name",
        "Total",
        "Paid",
        "Pending",
        "Date",
        "Status"
    ):

        table.heading(col, text=col)
        table.column(col, width=110)

    table.pack(
        fill="both",
        expand=True,
        padx=15,
        pady=10
    )

    cur.execute("""
    SELECT f.roll,s.name,
           f.total_fee,f.paid_fee,
           f.pending_fee,
           f.payment_date,f.status
    FROM fees f
    LEFT JOIN students s
    ON f.roll=s.roll
    """)

    for row in cur.fetchall():
        table.insert("", "end", values=row)


def fee_report(report_title, rows, color):

    window = tk.Toplevel(root)

    window.title(report_title)
    window.geometry("850x500")
    window.configure(bg=BG)

    tk.Label(
        window,
        text=report_title,
        font=("Arial", 20, "bold"),
        bg=BG,
        fg=color
    ).pack(pady=15)

    table = ttk.Treeview(
        window,
        columns=(
            "Roll",
            "Name",
            "Total",
            "Paid",
            "Pending",
            "Status"
        ),
        show="headings"
    )

    for col in (
        "Roll",
        "Name",
        "Total",
        "Paid",
        "Pending",
        "Status"
    ):

        table.heading(col, text=col)
        table.column(col, width=120)

    table.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=20
    )

    for row in rows:
        table.insert("", "end", values=row)


# ==========================================================
# ATTENDANCE
# ==========================================================

def attendance_page():

    clear_content()
    title("Student Attendance")

    form = tk.Frame(content, bg=BG)
    form.pack()

    roll = entry(form, "Roll Number", 0)
    att_date = entry(form, "Date", 1)

    att_date.insert(0, str(date.today()))

    tk.Label(
        form,
        text="Status",
        bg=BG
    ).grid(row=2, column=0, padx=10, pady=7)

    status = ttk.Combobox(
        form,
        values=["Present", "Absent"],
        width=23
    )

    status.grid(row=2, column=1)
    status.current(0)

    def save_attendance():

        cur.execute("""
        INSERT INTO attendance
        (roll,att_date,status)
        VALUES (?,?,?)
        """, (
            roll.get(),
            att_date.get(),
            status.get()
        ))

        conn.commit()

        messagebox.showinfo(
            "Success",
            "Attendance saved!"
        )

    button(
        content,
        "Save Attendance",
        save_attendance,
        ORANGE
    ).pack(pady=10)

    table = ttk.Treeview(
        content,
        columns=("Roll", "Date", "Status"),
        show="headings"
    )

    for col in ("Roll", "Date", "Status"):
        table.heading(col, text=col)

    table.pack(
        fill="both",
        expand=True,
        padx=30
    )

    cur.execute("""
    SELECT roll,att_date,status
    FROM attendance
    ORDER BY id DESC
    """)

    for row in cur.fetchall():
        table.insert("", "end", values=row)


# ==========================================================
# MARKS
# ==========================================================

def marks_page():

    clear_content()
    title("Examination & Marks")

    form = tk.Frame(content, bg=BG)
    form.pack()

    roll = entry(form, "Roll Number", 0)
    exam = entry(form, "Exam Name", 1)
    subject = entry(form, "Subject", 2)
    marks = entry(form, "Marks", 3)

    def save_marks():

        try:

            score = float(marks.get())

            cur.execute("""
            INSERT INTO marks
            (roll,exam,subject,marks)
            VALUES (?,?,?,?)
            """, (
                roll.get(),
                exam.get(),
                subject.get(),
                score
            ))

            conn.commit()

            messagebox.showinfo(
                "Success",
                "Marks saved!"
            )

            marks_page()

        except ValueError:

            messagebox.showerror(
                "Error",
                "Enter valid marks!"
            )

    button(
        content,
        "Save Marks",
        save_marks,
        PURPLE
    ).pack(pady=12)

    table = ttk.Treeview(
        content,
        columns=(
            "Roll",
            "Exam",
            "Subject",
            "Marks"
        ),
        show="headings"
    )

    for col in (
        "Roll",
        "Exam",
        "Subject",
        "Marks"
    ):
        table.heading(col, text=col)

    table.pack(
        fill="both",
        expand=True,
        padx=20
    )

    cur.execute("""
    SELECT roll,exam,subject,marks
    FROM marks
    ORDER BY id DESC
    """)

    for row in cur.fetchall():
        table.insert("", "end", values=row)


# ==========================================================
# LIBRARY
# ==========================================================

def library_page():

    clear_content()
    title("School Library")

    form = tk.Frame(content, bg=BG)
    form.pack()

    book_id = entry(form, "Book ID", 0)
    book_name = entry(form, "Book Name", 1)
    author = entry(form, "Author", 2)
    quantity = entry(form, "Quantity", 3)

    def add_book():

        try:

            cur.execute("""
            INSERT INTO library
            (book_id,book_name,author,quantity)
            VALUES (?,?,?,?)
            """, (
                book_id.get(),
                book_name.get(),
                author.get(),
                int(quantity.get())
            ))

            conn.commit()

            messagebox.showinfo(
                "Success",
                "Book added!"
            )

            library_page()

        except ValueError:

            messagebox.showerror(
                "Error",
                "Quantity must be a number!"
            )

        except sqlite3.IntegrityError:

            messagebox.showerror(
                "Error",
                "Book ID already exists!"
            )

    button(
        content,
        "Add Book",
        add_book,
        PURPLE
    ).pack(pady=12)

    table = ttk.Treeview(
        content,
        columns=(
            "Book ID",
            "Book Name",
            "Author",
            "Quantity"
        ),
        show="headings"
    )

    for col in (
        "Book ID",
        "Book Name",
        "Author",
        "Quantity"
    ):
        table.heading(col, text=col)

    table.pack(
        fill="both",
        expand=True,
        padx=20
    )

    cur.execute("""
    SELECT book_id,book_name,author,quantity
    FROM library
    """)

    for row in cur.fetchall():
        table.insert("", "end", values=row)


# ==========================================================
# TRANSPORT
# ==========================================================

def transport_page():

    clear_content()
    title("School Transport")

    form = tk.Frame(content, bg=BG)
    form.pack()

    roll = entry(form, "Roll Number", 0)
    bus = entry(form, "Bus Number", 1)
    route = entry(form, "Route", 2)
    pickup = entry(form, "Pickup Point", 3)
    fee = entry(form, "Transport Fee", 4)

    def save_transport():

        try:

            cur.execute("""
            INSERT INTO transport
            (roll,bus_no,route,pickup,fee)
            VALUES (?,?,?,?,?)
            """, (
                roll.get(),
                bus.get(),
                route.get(),
                pickup.get(),
                float(fee.get())
            ))

            conn.commit()

            messagebox.showinfo(
                "Success",
                "Transport record saved!"
            )

            transport_page()

        except ValueError:

            messagebox.showerror(
                "Error",
                "Enter valid transport fee!"
            )

    button(
        content,
        "Save Transport",
        save_transport,
        CYAN
    ).pack(pady=15)

    table = ttk.Treeview(
        content,
        columns=(
            "Roll",
            "Bus",
            "Route",
            "Pickup",
            "Fee"
        ),
        show="headings"
    )

    for col in (
        "Roll",
        "Bus",
        "Route",
        "Pickup",
        "Fee"
    ):
        table.heading(col, text=col)

    table.pack(
        fill="both",
        expand=True,
        padx=20
    )

    cur.execute("""
    SELECT roll,bus_no,route,pickup,fee
    FROM transport
    """)

    for row in cur.fetchall():
        table.insert("", "end", values=row)


# ==========================================================
# NOTICE BOARD
# ==========================================================

def notice_page():

    clear_content()
    title("School Notice Board")

    form = tk.Frame(content, bg=BG)
    form.pack()

    notice_title = entry(form, "Notice Title", 0)
    notice_date = entry(form, "Date", 1)

    notice_date.insert(0, str(date.today()))

    tk.Label(
        form,
        text="Message",
        bg=BG
    ).grid(row=2, column=0, padx=10, pady=10)

    message = tk.Text(
        form,
        width=30,
        height=5
    )

    message.grid(row=2, column=1)

    def add_notice():

        cur.execute("""
        INSERT INTO notices
        (title,message,notice_date)
        VALUES (?,?,?)
        """, (
            notice_title.get(),
            message.get("1.0", tk.END),
            notice_date.get()
        ))

        conn.commit()

        messagebox.showinfo(
            "Success",
            "Notice published!"
        )

        notice_page()

    button(
        content,
        "Publish Notice",
        add_notice,
        ORANGE
    ).pack(pady=15)

    table = ttk.Treeview(
        content,
        columns=(
            "Title",
            "Message",
            "Date"
        ),
        show="headings"
    )

    for col in ("Title", "Message", "Date"):
        table.heading(col, text=col)

    table.column("Title", width=180)
    table.column("Message", width=450)
    table.column("Date", width=120)

    table.pack(
        fill="both",
        expand=True,
        padx=20
    )

    cur.execute("""
    SELECT title,message,notice_date
    FROM notices
    ORDER BY id DESC
    """)

    for row in cur.fetchall():
        table.insert("", "end", values=row)


# ==========================================================
# STAFF
# ==========================================================

def staff_page():

    clear_content()
    title("School Staff Management")

    form = tk.Frame(content, bg=BG)
    form.pack()

    staff_id = entry(form, "Staff ID", 0)
    name = entry(form, "Staff Name", 1)
    position = entry(form, "Position", 2)
    phone = entry(form, "Phone", 3)
    salary = entry(form, "Salary", 4)

    def add_staff():

        try:

            cur.execute("""
            INSERT INTO staff
            (staff_id,name,position,phone,salary)
            VALUES (?,?,?,?,?)
            """, (
                staff_id.get(),
                name.get(),
                position.get(),
                phone.get(),
                salary.get()
            ))

            conn.commit()

            messagebox.showinfo(
                "Success",
                "Staff added!"
            )

            staff_page()

        except sqlite3.IntegrityError:

            messagebox.showerror(
                "Error",
                "Staff ID already exists!"
            )

    button(
        content,
        "Add Staff",
        add_staff,
        BLUE
    ).pack(pady=15)

    table = ttk.Treeview(
        content,
        columns=(
            "ID",
            "Name",
            "Position",
            "Phone",
            "Salary"
        ),
        show="headings"
    )

    for col in (
        "ID",
        "Name",
        "Position",
        "Phone",
        "Salary"
    ):
        table.heading(col, text=col)

    table.pack(
        fill="both",
        expand=True,
        padx=20
    )

    cur.execute("""
    SELECT staff_id,name,position,phone,salary
    FROM staff
    """)

    for row in cur.fetchall():
        table.insert("", "end", values=row)


# ==========================================================
# SEARCH STUDENT
# ==========================================================

def search_student():

    window = tk.Toplevel(root)
    window.title("Search Student")
    window.geometry("900x500")
    window.configure(bg=BG)

    tk.Label(
        window,
        text="Search Student",
        font=("Arial", 20, "bold"),
        bg=BG,
        fg="#172554"
    ).pack(pady=15)

    search_frame = tk.Frame(
        window,
        bg=BG
    )

    search_frame.pack()

    search_box = tk.Entry(
        search_frame,
        width=30,
        font=("Arial", 12)
    )

    search_box.pack(
        side="left",
        padx=10
    )

    table = ttk.Treeview(
        window,
        columns=(
            "Roll",
            "Name",
            "Class",
            "Section",
            "Father",
            "Phone"
        ),
        show="headings"
    )

    for col in (
        "Roll",
        "Name",
        "Class",
        "Section",
        "Father",
        "Phone"
    ):
        table.heading(col, text=col)

    table.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=20
    )

    def search():

        for item in table.get_children():
            table.delete(item)

        value = search_box.get()

        cur.execute("""
        SELECT roll,name,class_name,
               section,father,phone
        FROM students
        WHERE roll LIKE ?
        OR name LIKE ?
        """, (
            "%" + value + "%",
            "%" + value + "%"
        ))

        for row in cur.fetchall():
            table.insert(
                "",
                "end",
                values=row
            )

    button(
        search_frame,
        "Search",
        search,
        BLUE
    ).pack(side="left")


# ==========================================================
# ABOUT
# ==========================================================

def about_page():

    clear_content()

    title("About School Management System")

    text = """
SCHOOL MANAGEMENT SYSTEM

Technology Used:
• Python
• Tkinter
• SQLite

Modules:
• Student Management
• Teacher Management
• Fee Management
• Attendance
• Examination & Marks
• Library
• Transport
• Notice Board
• Staff Management
• Dashboard
• Admin Login

This system helps a school manage
its daily records efficiently.
"""

    tk.Label(
        content,
        text=text,
        font=("Arial", 14),
        bg=BG,
        justify="left"
    ).pack(pady=30)


# ==========================================================
# MAIN APPLICATION
# ==========================================================

def main_application():

    for widget in root.winfo_children():
        widget.destroy()

    root.geometry("1250x720")
    root.title("School Management System")

    # Sidebar
    sidebar = tk.Frame(
        root,
        bg=SIDEBAR,
        width=235
    )

    sidebar.pack(
        side="left",
        fill="y"
    )

    sidebar.pack_propagate(False)

    tk.Label(
        sidebar,
        text="SCHOOL\nMANAGEMENT",
        font=("Arial", 18, "bold"),
        bg=SIDEBAR,
        fg="white"
    ).pack(pady=25)

    def menu(text, command):

        tk.Button(
            sidebar,
            text=text,
            command=command,
            bg="#1e3a8a",
            fg="white",
            activebackground=BLUE,
            activeforeground="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            width=25,
            pady=7,
            cursor="hand2"
        ).pack(pady=2)

    menu("🏠 Dashboard", dashboard)
    menu("👨‍🎓 Students", student_page)
    menu("🔍 Search Student", search_student)
    menu("👨‍🏫 Teachers", teacher_page)
    menu("💰 Fees", fee_page)
    menu("📅 Attendance", attendance_page)
    menu("📝 Exams & Marks", marks_page)
    menu("📚 Library", library_page)
    menu("🚌 Transport", transport_page)
    menu("📢 Notices", notice_page)
    menu("👨‍💼 Staff", staff_page)
    menu("ℹ About", about_page)

    # Logout
    tk.Button(
        sidebar,
        text="🚪 Logout",
        command=login_page,
        bg="#991b1b",
        fg="white",
        activebackground="#dc2626",
        activeforeground="white",
        font=("Arial", 10, "bold"),
        relief="flat",
        width=25,
        pady=8,
        cursor="hand2"
    ).pack(
        side="bottom",
        pady=20
    )

    # Content
    global content

    content = tk.Frame(
        root,
        bg=BG
    )

    content.pack(
        side="right",
        fill="both",
        expand=True
    )

    dashboard()


# ==========================================================
# CLOSE PROGRAM
# ==========================================================

def close_program():

    conn.close()
    root.destroy()


root.protocol(
    "WM_DELETE_WINDOW",
    close_program
)


# ==========================================================
# START WITH LOGIN
# ==========================================================

login_page()

root.mainloop()