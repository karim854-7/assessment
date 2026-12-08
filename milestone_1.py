# Milestone 1: Student class with name, ID and grade
 
class Student:
    def __init__(self, name, student_id, grade):
        self.name = name
        self.student_id = student_id
        self.grade = grade
 
    def display_info(self):
        print("Name:", self.name)
        print("ID:", self.student_id)
        print("Grade:", self.grade)
 
 
student1 = Student("Kamal", 202500395, 90)
student1.display_info()