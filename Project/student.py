# Student class
class Student:
    def __init__(self, student_id, name, major):
        self.__student_id = int(student_id)
        self.__name = name
        self.__major = major

    # Return student ID.
    def get_student_id(self):
        return self.__student_id

    # Return name of student.
    def get_name(self):
        return self.__name

    # Return studen'ts major.
    def get_major(self):
        return self.__major