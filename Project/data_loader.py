from student import Student
from course import Course

import pickle

class DataLoader:
    """Reads student and course data from pickled .dat files and loads data into
    the database. Existing rows should be updated and new rows inserted.
    Each file load is committed as a single transaction.
    """

    def __init__(self, db):
        self.__db = db

    def load_students(self, file_path):
        # Unpickle the list of (StudentID, Name, Major) tuples from file_path.
        # Commit once when file is successfully loaded.
        # Return (inserted_count, updated_count)

        # Insert and updated count values started at zero.
        insert_count = 0
        updated_count = 0

        # Dictionary to store students.
        student_contents = {}

        try:
            # Unpickle from file path to load contents.
            with open(file_path, 'rb') as output:
                student_contents = pickle.load(output)

            for student in student_contents:
                # Assign student ID, name, and major.
                student_id, name, major = list(student)

                # Creating Student object.
                student_obj = Student(student_id, name, major)

                # Check if the student ID already exists in Student table in the database.
                does_student_id_exist = self.__db.student_exists(student_obj.get_student_id())

                if does_student_id_exist:
                    # Update student in Student table.
                    self.__db.update_student(student_obj)
                    updated_count += 1
                else:
                    # Add new student in Student table.
                    self.__db.add_student(student_obj)
                    insert_count += 1

                # Commit changes.
                self.__db.commit()
        except FileExistsError as file_error:
            print(file_error)

        # Return number of inserted and updated counts. 
        return insert_count, updated_count

    def load_courses(self, file_path):
        # Unpickle the list of (CourseID, Title, Department, Credits) tuples
        # from file_path. Commit once after the entire file has been processed. 
        # Return(inserted_count, updated_count).

        # Insert and updated count values started at zero.
        insert_count = 0
        updated_count = 0

        # Dictionary to store students.
        course_contents = {}

        try:
            # Unpickle from file path to load contents.
            with open(file_path, 'rb') as output:
                course_contents = pickle.load(output)

            for course in course_contents:
                # Assign course ID, title, department, and credits. 
                course_id, title, department, num_credits = list(course)

                # Creating Course object
                course_obj = Course(course_id, title, department, num_credits)

                # Check if the course ID already exists in the Course table in the database.
                does_course_id_exist = self.__db.course_exists(course_obj.get_course_id())

                if does_course_id_exist:
                    # Update course in Course table.
                    self.__db.update_course(course_obj)
                    updated_count += 1
                else:
                    self.__db.add_course(course_obj)
                    insert_count += 1

            # Commit changes.
            self.__db.commit()
        except FileExistsError as file_error:
            print(file_error)

        # Return number of inserted and updated counts
        return insert_count, updated_count