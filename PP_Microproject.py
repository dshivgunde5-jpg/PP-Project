import tkinter as tk

class Student:
    def __init__(self, name, dept, year, python, da, maths, os):
        self.name = name
        self.dept = dept
        self.year = year
        self.python = python
        self.da = da
        self.maths = maths
        self.os = os

    def calculate_total(self):
        return self.python + self.da + self.maths + self.os

    def calculate_percentage(self):
        return (self.calculate_total() / 400) * 100

    def calculate_grade(self):
        percentage = self.calculate_percentage()
        if percentage >= 90:
            return "A"
        elif percentage >= 75:
            return "B"
        elif percentage >= 50:
            return "C"
        else:
            return "Fail"


root = tk.Tk()
root.title("Student Grade Calculator")
root.geometry("400x500")

def calculate_grade():
    try:

        name = name_entry.get()
        dept = dept_entry.get()
        year = year_entry.get()

        python_marks = int(python_entry.get())
        da_marks = int(da_entry.get())
        maths_marks = int(maths_entry.get())
        os_marks = int(os_entry.get())

        student = Student(name, dept, year, python_marks, da_marks, maths_marks, os_marks)

        total = student.calculate_total()
        percentage = student.calculate_percentage()
        grade = student.calculate_grade()

        result_label.config(
            text=
            f"Student Name: {student.name}\n"
            f"Department: {student.dept}\n"
            f"Year: {student.year}\n\n"
            f"Total Marks: {total}\n"
            f"Percentage: {percentage:.2f}\n"
            f"Grade: {grade}"
        )

    except ValueError:
        result_label.config(text="Please enter valid numeric marks!")


tk.Label(root, text="Student Grade Calculator").pack()

tk.Label(root, text="Student Name").pack()
name_entry = tk.Entry(root)
name_entry.pack()

tk.Label(root, text="Department").pack()
dept_entry = tk.Entry(root)
dept_entry.pack()

tk.Label(root, text="Year").pack()
year_entry = tk.Entry(root)
year_entry.pack()

tk.Label(root, text="Python Marks").pack()
python_entry = tk.Entry(root)
python_entry.pack()

tk.Label(root, text="DA Marks").pack()
da_entry = tk.Entry(root)
da_entry.pack()

tk.Label(root, text="Maths Marks").pack()
maths_entry = tk.Entry(root)
maths_entry.pack()

tk.Label(root, text="OS Marks").pack()
os_entry = tk.Entry(root)
os_entry.pack()

tk.Button(root, text="Calculate Result", command=calculate_grade, bg="blue", fg="white").pack()

result_label = tk.Label(root, text="")
result_label.pack()

root.mainloop()
