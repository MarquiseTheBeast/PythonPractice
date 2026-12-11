# Enrollment class
class Enrollment:
    def __init__(self, enrollment_id, student_id, course_id, enroll_date):
        self.__enrollment_id = int(enrollment_id)
        self.__student_id = int(student_id)
        self.__course_id = int(course_id)
        self.__enroll_date = enroll_date

    # Return enrollmentID.
    def get_enrollment_id(self):
        return self.__enrollment_id
    
    # Return StudentDD.
    def get_student_id(self):
        return self.__student_id

    # Return CourseID.
    def get_course_id(self):
        return self.__course_id

    # Return enroll date.
    def get_enroll_date(self):
        return self.__enroll_date