import tkinter as tk
from tkinter import ttk, messagebox

# ----- Initial window (replace with your class starter code if different) -----
root = tk.Tk()
root.title("Student Registration Form")
root.geometry("480x680")

# 1. Label: heading
tk.Label(root, text="Student Registration", font=("Arial", 16, "bold")).pack(pady=10)

# 2. Frame: holds the form in a grid
form = tk.Frame(root)
form.pack(padx=20, fill="x")
form.columnconfigure(1, weight=1)


def add_row(row, text, widget):
    tk.Label(form, text=text).grid(row=row, column=0, sticky="nw", pady=4)
    widget.grid(row=row, column=1, sticky="w", pady=4, padx=10)


# 3. Entry: one line of text
name_entry = tk.Entry(form, width=30)
add_row(0, "Name:", name_entry)

# 4. Spinbox: pick a number
age_spin = tk.Spinbox(form, from_=16, to=60, width=8)
add_row(1, "Age:", age_spin)

# 5. Radiobutton: choose one option
gender = tk.StringVar(value="Male")
gender_frame = tk.Frame(form)
for option in ("Male", "Female"):
    tk.Radiobutton(gender_frame, text=option, variable=gender, value=option).pack(side="left")
add_row(2, "Gender:", gender_frame)

# 6. Combobox: drop-down list
program = ttk.Combobox(form, values=["BSSE", "BSCS", "BSIT", "BSAI"], state="readonly")
program.current(0)
add_row(3, "Program:", program)

# 7. Listbox: choose several items
courses = tk.Listbox(form, selectmode="multiple", height=4, exportselection=False)
for course in ("OSSD", "Databases", "Networks", "AI"):
    courses.insert("end", course)
add_row(4, "Courses:", courses)

# 8. Scale: slider
semester = tk.Scale(form, from_=1, to=8, orient="horizontal", length=180)
add_row(5, "Semester:", semester)

# 9. Text: several lines of text
address = tk.Text(form, width=28, height=3)
add_row(6, "Address:", address)

# 10. Checkbutton: on/off option
agree = tk.BooleanVar()
tk.Checkbutton(root, text="I confirm the details are correct", variable=agree).pack(pady=5)

# 11. Progressbar: shows how much of the form is done
progress = ttk.Progressbar(root, length=300, maximum=4)
progress.pack(pady=5)


def submit():
    name = name_entry.get().strip()
    selected = [courses.get(i) for i in courses.curselection()]
    home = address.get("1.0", "end").strip()
    progress["value"] = sum([bool(name), bool(selected), bool(home), agree.get()])

    if progress["value"] < 4:
        messagebox.showwarning(
            "Incomplete", "Enter your name and address, pick a course and tick the box."
        )
        return

    messagebox.showinfo(
        "Registered",
        f"Name: {name}\nAge: {age_spin.get()}\nGender: {gender.get()}\n"
        f"Program: {program.get()}\nSemester: {semester.get()}\n"
        f"Courses: {', '.join(selected)}\nAddress: {home}",
    )


def clear():
    name_entry.delete(0, "end")
    address.delete("1.0", "end")
    courses.selection_clear(0, "end")
    age_spin.delete(0, "end")
    age_spin.insert(0, "16")
    gender.set("Male")
    program.current(0)
    semester.set(1)
    agree.set(False)
    progress["value"] = 0


# 12. Button: actions
buttons = tk.Frame(root)
buttons.pack(pady=10)
tk.Button(buttons, text="Submit", width=10, command=submit).pack(side="left", padx=5)
tk.Button(buttons, text="Clear", width=10, command=clear).pack(side="left", padx=5)
tk.Button(buttons, text="Exit", width=10, command=root.destroy).pack(side="left", padx=5)

root.mainloop()
