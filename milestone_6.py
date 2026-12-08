# Milestone 6: Grades_sort - ascending by average grade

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


student1 = GraduateStudent("Ahmed", "G101")
student2 = UndergraduateStudent("Sara", "U202")

student1.add_grades(80)
student1.add_grades(90)
student1.add_grades(85)

student2.add_grades(60)
student2.add_grades(75)
student2.add_grades(70)

student1.display_info()
print()
student2.display_info()

student3 = UndergraduateStudent("Omar", "U303")
student3.add_grades(50)
student3.add_grades(55)
student3.add_grades(40)

students = [student1, student2, student3]
print("\nSorted by average (lowest first):")
for s in Grades_sort(students):
    print(s.name, round(s.calculate_average(), 2))
