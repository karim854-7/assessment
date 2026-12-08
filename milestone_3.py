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
 
 
student1 = Student("Ahmed", 101)
student1.add_grades(80)
student1.add_grades(90)
student1.add_grades(10)        # rejected
student1.display_info()