# Milestone 8: test cases (run this file)

from milestone_7 import Student, GraduateStudent, save_students, read_students


def test_valid_average():
    s = Student("Ali", "1")
    s.add_grades(80)
    s.add_grades(90)
    s.add_grades(70)
    assert s.calculate_average() == 80
    print("Test 1 passed: valid grades give correct average")


def test_invalid_grades():
    s = Student("Ali", "1")
    assert s.add_grades(101) == False
    assert s.add_grades(-5) == False
    assert s.get_grades() == []
    print("Test 2 passed: invalid grades rejected")


def test_no_grades():
    s = Student("Ali", "1")
    assert s.calculate_average() == 0
    print("Test 3 passed: student with no grades handled")


def test_read_file():
    s = GraduateStudent("Sara", "2")
    s.add_grades(60)
    s.add_grades(80)
    save_students([s], "test_file.txt")
    result = read_students("test_file.txt")
    assert len(result) == 1
    assert result[0].name == "Sara"
    assert result[0].calculate_average() == 70
    print("Test 4 passed: file read correctly")


def test_missing_file():
    result = read_students("does_not_exist.txt")
    assert result == []
    print("Test 5 passed: missing file does not crash")


test_valid_average()
test_invalid_grades()
test_no_grades()
test_read_file()
test_missing_file()
print("All tests passed")
