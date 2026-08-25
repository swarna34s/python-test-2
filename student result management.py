students = {
    "Aman":[80,75,90],
    "Riya":[90,85,95],
    "Rahul":[60,55,70]
}

for name, marks in students.items():
    total = sum(marks)
    per = total / 3
    grade = "A" if per >= 80 else "B" if per >= 60 else "C"
    print(name, total, per, grade)

topper = max(students, key=lambda x: sum(students[x]))
print("Topper:", topper)