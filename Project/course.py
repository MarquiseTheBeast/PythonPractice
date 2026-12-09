# Course class
class Course:
    # Each course contains an ID, title name, department, and number of credits.
    def __init__(self, course_ID, title, department, num_credits):
        self.__course_ID = int(course_ID)
        self.__title = title
        self.__department = department
        self.__credits = int(num_credits)

    # Return course ID.
    def get_course_id(self):
        return self.__course_ID

    # Return name of title.
    def get_title(self):
        return self.__title

    # Return department.
    def get_department(self):
        return self.__department

    # Return number of credits.
    def get_credits(self):
        return self.__credits
