from task import Student


def run_tests():
    s = Student("Alex")
    s.add_grade(80)
    s.add_grade(90)
    s.add_grade(100)
    assert s.average_grade() == 90

    empty_student = Student("Empty")
    assert empty_student.average_grade() == 0


if __name__ == "__main__":
    run_tests()
    print("All tests passed! ✅")
