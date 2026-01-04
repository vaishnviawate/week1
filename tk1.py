import tkinter as tk
from tkinter import messagebox

def calculate():
    try:
        marks = [
            int(e1.get()), int(e2.get()),
            int(e3.get()), int(e4.get()),
            int(e5.get())
        ]

        for m in marks:
            if m < 0 or m > 100:
                raise ValueError

        total = sum(marks)
        avg = total / 5

        if avg >= 90:
            grade = "A"
        elif avg >= 75:
            grade = "B"
        elif avg >= 60:
            grade = "C"
        elif avg >= 50:
            grade = "D"
        else:
            grade = "F"

        result = "PASS" if avg >= 50 else "FAIL"

        lbl_result.config(
            text=f"Total: {total}\nAverage: {avg:.2f}\nGrade: {grade}\nResult: {result}"
        )

    except ValueError:
        messagebox.showerror("Invalid Input", "Enter marks between 0 and 100")

root = tk.Tk()
root.title("Grade Calculator")
root.geometry("300x350")

tk.Label(root, text="Student Marks", font=("Arial", 14)).pack(pady=10)

frame = tk.Frame(root)
frame.pack()

labels = ["Maths", "Science", "English", "Computer", "Social"]
entries = []

for i in range(5):
    tk.Label(frame, text=labels[i]).grid(row=i, column=0)
    e = tk.Entry(frame)
    e.grid(row=i, column=1)
    entries.append(e)

e1, e2, e3, e4, e5 = entries

tk.Button(root, text="Calculate", command=calculate).pack(pady=15)

lbl_result = tk.Label(root, text="", font=("Arial", 11))
lbl_result.pack()

root.mainloop()