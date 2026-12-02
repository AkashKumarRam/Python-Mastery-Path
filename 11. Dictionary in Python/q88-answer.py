"""
Design a dictionary where each key is a student's name and the corresponding
value is a list of their marks in 3 different subjects. Calculate and print
the total marks and average marks for each student.
"""

students = {
    "Akash": [97, 94, 91],
    "Subarata": [78, 88, 92],
    "Monu": [67, 89, 60],
}

for student, marks in students.items():
    total = sum(marks)
    average = total / len(marks)

    print(
        f"{student} has scored total of - {total} and marks with average of - {average:.2f}"
    )
