import tkinter as tk
from tkinter import messagebox

users = []
courses = []
enrollments = []

def add_user():
    name = user_name.get()
    role = user_role.get()

    if name == "" or role == "":
        messagebox.showerror("Error", "Enter all fields")
        return

    users.append({
        "id": len(users) + 1,
        "name": name,
        "role": role
    })

    messagebox.showinfo("Success", "User added successfully")
    user_name.set("")
    user_role.set("")

def add_course():
    title = course_title.get()
    teacher = teacher_id.get()

    if title == "" or teacher == "":
        messagebox.showerror("Error", "Enter all fields")
        return

    courses.append({
        "id": len(courses) + 1,
        "title": title,
        "teacher_id": teacher
    })

    messagebox.showinfo("Success", "Course added successfully")
    course_title.set("")
    teacher_id.set("")

def enroll_student():
    student = student_id.get()
    course = course_id.get()

    if student == "" or course == "":
        messagebox.showerror("Error", "Enter all fields")
        return

    enrollments.append({
        "student_id": student,
        "course_id": course
    })

    messagebox.showinfo("Success", "Student enrolled successfully")
    student_id.set("")
    course_id.set("")

app = tk.Tk()
app.title("Educational Platform")
app.geometry("400x500")

user_name = tk.StringVar()
user_role = tk.StringVar()
course_title = tk.StringVar()
teacher_id = tk.StringVar()
student_id = tk.StringVar()
course_id = tk.StringVar()

tk.Label(app, text="Educational Platform", font=("Arial", 16, "bold")).pack(pady=10)

tk.Label(app, text="Add User (Name / Role)").pack()
tk.Entry(app, textvariable=user_name).pack()
tk.Entry(app, textvariable=user_role).pack()
tk.Button(app, text="Add User", command=add_user).pack(pady=5)

tk.Label(app, text="Add Course (Title / Teacher ID)").pack()
tk.Entry(app, textvariable=course_title).pack()
tk.Entry(app, textvariable=teacher_id).pack()
tk.Button(app, text="Add Course", command=add_course).pack(pady=5)

tk.Label(app, text="Enroll Student (Student ID / Course ID)").pack()
tk.Entry(app, textvariable=student_id).pack()
tk.Entry(app, textvariable=course_id).pack()
tk.Button(app, text="Enroll", command=enroll_student).pack(pady=10)

app.mainloop()
