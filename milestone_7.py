# Milestone 7: save_students and read_students

class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.__grades = []          # private

    def get_grades(self):
        return self.__grades

    def add_grades(self, grade):
        if 0 <= grade <= 100:
            self.__grades.append(grade)
            return True
        else:
            print("Invalid grade, must be between 0 and 100")
            return False

    def calculate_average(self):
        if len(self.__grades) == 0:
            return 0
        return sum(self.__grades) / len(self.__grades)

    def calculate_grade(self):
        if self.calculate_average() >= 50:
            return "Pass"
        else:
            return "Fail"

    def display_info(self):
        print("Name:", self.name)
        print("ID:", self.student_id)
        print("Grades:", self.get_grades())
        print("Average:", round(self.calculate_average(), 2))
        print("Result:", self.calculate_grade())


class GraduateStudent(Student):
    def calculate_grade(self):
        if self.calculate_average() >= 70:
            return "Pass"
        else:
            return "Fail"


class UndergraduateStudent(Student):
    def calculate_grade(self):
        average = self.calculate_average()
        if average >= 85:
            return "A"
        elif average >= 70:
            return "B"
        elif average >= 50:
            return "C"
        else:
            return "F"


def Grades_sort(students):
    n = len(students)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if students[j].calculate_average() > students[j + 1].calculate_average():
                temp = students[j]
                students[j] = students[j + 1]
                students[j + 1] = temp
    return students


def save_students(students, filename):
    file = open(filename, "w")
    for s in students:
        line = type(s).__name__ + "," + s.name + "," + str(s.student_id)
        for g in s.get_grades():
            line = line + "," + str(g)
        file.write(line + "\n")
    file.close()


def read_students(filename):
    students = []
    try:
        file = open(filename, "r")
    except FileNotFoundError:
        print("File not found:", filename)
        return students
    for line in file:
        parts = line.strip().split(",")
        if len(parts) < 3:
            continue
        if parts[0] == "GraduateStudent":
            s = GraduateStudent(parts[1], parts[2])
        else:
            s = UndergraduateStudent(parts[1], parts[2])
        for g in parts[3:]:
            s.add_grades(float(g))
        students.append(s)
    file.close()
    return students


if __name__ == "__main__":
    student1 = GraduateStudent("Ahmed", "G101")
    student1.add_grades(80)
    student1.add_grades(90)
    student2 = UndergraduateStudent("Sara", "U202")
    student2.add_grades(60)
    student2.add_grades(75)

    save_students([student1, student2], "students.txt")
    loaded = read_students("students.txt")
    for s in loaded:
        s.display_info()
        print()

    read_students("missing.txt")     # does not crash
