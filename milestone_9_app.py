# Milestone 9: teacher interface (run on the Raspberry Pi with: python3 milestone_9_app.py)

from milestone_7 import GraduateStudent, UndergraduateStudent, Grades_sort, save_students, read_students

filename = "students.txt"
students = read_students(filename)

while True:
    print("\n===== Student Grade System =====")
    print("1. Add student")
    print("2. Enter grade")
    print("3. Save records")
    print("4. Retrieve records")
    print("5. Show all students (sorted)")
    print("6. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Name: ")
        student_id = input("ID: ")
        kind = input("Graduate or Undergraduate (g/u): ")
        if kind == "g":
            students.append(GraduateStudent(name, student_id))
        else:
            students.append(UndergraduateStudent(name, student_id))
        print("Student added")

    elif choice == "2":
        student_id = input("Student ID: ")
        found = False
        for s in students:
            if s.student_id == student_id:
                found = True
                try:
                    grade = float(input("Grade: "))
                    if s.add_grades(grade):
                        print("Grade added")
                except ValueError:
                    print("Please enter a number")
        if not found:
            print("Student not found")

    elif choice == "3":
        save_students(students, filename)
        print("Records saved")

    elif choice == "4":
        students = read_students(filename)
        print(len(students), "students loaded")

    elif choice == "5":
        if len(students) == 0:
            print("No students yet")
        for s in Grades_sort(students):
            s.display_info()
            print()

    elif choice == "6":
        print("Goodbye")
        break

    else:
        print("Invalid option")
