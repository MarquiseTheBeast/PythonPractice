import sqlite3

from student import Student
from course import Course

class RegistrationDatabase:
    """Handles all SQLite operations for the College Registration System."""

    def __init__(self, db_name):
        self.__conn = sqlite3.connect(db_name)
        self.__conn.execute('PRAGMA foreign_keys = ON')
        self.__cur = self.__conn.cursor()
        self.__create_tables()

    # Creating the Students, Courses, and Enrollments tables if not already exist. 
    # Defining the Unique constraint for each table and FOREIGN KEY columns for Enrollments.
    def __create_tables(self):
        try:
            student_table = '''CREATE TABLE IF NOT EXISTS StudentTable 
            (StudentID INTEGER PRIMARY KEY NOT NULL, 
            Name TEXT NOT NULL, 
            Major TEXT NOT NULL)'''
            self.__cur.execute(student_table)
    
            course_table = '''CREATE TABLE IF NOT EXISTS CourseTable 
            (CourseID INTEGER PRIMARY KEY NOT NULL, 
            Title TEXT NOT NULL, 
            Department TEXT NOT NULL, 
            Credits INTEGER NOT NULL)'''
            self.__cur.execute(course_table)
    
            enrollment_table = '''CREATE TABLE IF NOT EXISTS EnrollmentTable 
            (EnrollmentID INTEGER PRIMARY KEY NOT NULL, 
            StudentID INTEGER NOT NULL, 
            CourseID INTEGER NOT NULL, 
            EnrollDate TEXT NOT NULL, 
            FOREIGN KEY(StudentID) REFERENCES StudentTable(StudentID), 
            FOREIGN KEY(CourseID) REFERENCES CourseTable(CourseID))'''
            self.__cur.execute(enrollment_table)
        except sqlite3.Error as err:
            print(err)
            self.__conn.close()

    # ---------------- Students ----------------

    # Insert a new row into the Students table using the given Student object.
    def add_student(self, student):
        try:
            self.__cur.execute('''INSERT INTO StudentTable (StudentID, Name, Major) VALUES (?, ?, ?)''', (student.get_student_id(), student.get_name(), student.get_major()))
        except sqlite3.Error as err:
            print(err)
            self.rollback()
    
    # Update the Name and Major columns of the row whose StudentID matches the given Student object.
    def update_student(self, student):
        try:
            self.__cur.execute('''UPDATE StudentTable Set Name = ? WHERE StudentID == ?''', (student.get_name(), student.get_student_id()))
            self.__cur.execute('''UPDATE StudentTable Set Major = ? WHERE StudentID == ?''', (student.get_major(), student.get_student_id()))
        except sqlite3.Error as err:
            print(err)
            self.rollback()

    # Return True if a row with this StudentID exists in Students, False otherwise.
    def student_exists(self, student_id):
        try:
            # Getting all the current existing student ID numbers from Students.
            self.__cur.execute('SELECT StudentID FROM StudentTable')
            student_id_result = self.__cur.fetchall()

            # Loop to check if the student ID exists in Students. If it does exist, return True.
            for id_ in student_id_result:
                if student_id == id_[0]:
                    return True
        except sqlite3.Error as err:
            print(err)
            return None
        
        return False
    
    # Return a list of Student objects, one per row in Students, ordered by StudentID.
    def get_all_students(self):
        # List to store Student objects.
        student_objects = []

        try: 
            # Get all students row and columns from Students.
            self.__cur.execute('SELECT * FROM StudentTable')
            students_result = self.__cur.fetchall()

            # Loop through each student from the results. 
            for student in students_result:
                # Assigning student ID, name, and major. 
                student_id, student_name, student_major = list(student)

                # Create student object and add to object list.
                new_student = Student(student_id, student_name, student_major)
                student_objects.append(new_student)

            # Return Student object list.
            return student_objects
        except sqlite3.Error as err:
            print(err)
            self.rollback()

        return None

    # ---------------- Courses ----------------

    # Insert a new row into the Courses table using the given Course object.
    def add_course(self, course):
        try:
            self.__cur.execute('''INSERT INTO CourseTable (CourseID, Title, Department, Credits) VALUES (?, ?, ?, ?)''', (course.get_course_id(), course.get_title(), course.get_department(), course.get_credits()))
        except sqlite3.Error as err:
            print(err)
            self.rollback()

    # Update the Title, Department, and Credits columns of the row whose CourseID matches the given Course object.
    def update_course(self, course):
        try:
            self.__cur.execute('''UPDATE CourseTable SET Title = ? WHERE CourseID == ?''', (course.get_title(), course.get_course_id()))
            self.__cur.execute('''UPDATE CourseTable SET Department = ? WHERE CourseID == ?''', (course.get_department(), course.get_course_id()))
            self.__cur.execute('''UPDATE CourseTable SET Credits = ? WHERE CourseID == ?''', (course.get_credits(), course.get_course_id()))
        except sqlite3.Error as err:
            print(err)
            self.rollback()

    # Return True if a row with this CourseID exists in Courses, False otherwise.
    def course_exists(self, course_id):
        try:
            # Getting all the current existing course ID numbers from Courses.
            self.__cur.execute('SELECT CourseID FROM CourseTable')
            course_id_result = self.__cur.fetchall()

            # Loop to check if the course ID exists in Courses.
            for id_ in course_id_result:
                if course_id == id_[0]:
                    return True
        except sqlite3.Error as err:
            print(err)
            return None
            
        return False
   
    # Return a list of Course objects, one per row in Courses, ordered by CourseID.
    def get_all_courses(self):
        # List to store Course objects. 
        course_objects = []

        try:
            # Get all course row and columns from Course table.
            self.__cur.execute('SELECT * FROM CourseTable')
            courses_result = self.__cur.fetchall()

            # Loop through each course from course table.
            for course in courses_result:
                # Assigning course ID, title, department, and credits.
                course_id, course_title, course_department, course_credits = list(course)

                # Create Course object and add to object list.
                new_course_object = Course(course_id, course_title, course_department, course_credits)
                course_objects.append(new_course_object)

            # Return course object list.
            return course_objects
        except sqlite3.Error as err:
            print(err)
            self.rollback()

        return None

    # ---------------- Enrollments ----------------

    # Insert a new row into the Enrollments table using the given Enrollment object. Then, commit immediately.
    def add_enrollment(self, enrollment):

        current_enrollment_id = enrollment.get_enrollment_id()

        try: 
            # Getting all Student IDs and Course IDs from Enrollment table.
            self.__cur.execute('SELECT StudentID, CourseID FROM EnrollmentTable')
            id_results = self.__cur.fetchall()

            # Loop through each result.
            for id_ in id_results:
                student_id, course_id = list(id_)

                # Using StudentID and CourseID from Enrollment object, check if both IDs already exist in Enrollment table. 
                if enrollment.get_student_id() == student_id and enrollment.get_course_id() == course_id:
                    # This method will be used to grab the EnrollmentID from the Enrollment table by using the selected StudentID and CourseID provided. The EnrollmentID will then be used into the INSERT execute that will throw an error and prevent duplication enrollment of an already existing StudentID and CourseID in Enrollment. 
                    self.__cur.execute('SELECT EnrollmentID FROM EnrollmentTable WHERE StudentID = ? AND CourseID = ?', (enrollment.get_student_id(), enrollment.get_course_id()))
                    enrollment_id_result = self.__cur.fetchone()
                    current_enrollment_id = enrollment_id_result[0]
                    break

            # Insert into Enrollment Table.
            self.__cur.execute('''INSERT INTO EnrollmentTable (EnrollmentID, StudentID, CourseID, EnrollDate) VALUES (?, ?, ?, ?)''', (current_enrollment_id, enrollment.get_student_id(), enrollment.get_course_id(), enrollment.get_enroll_date()))    

            # Commit changes.
            self.commit()
            print("Enrollment added.")
        except sqlite3.IntegrityError as err:
            print(f"{err}. Cannot add duplicate enrollment.")
            self.rollback()
        except Exception as exc:
            print(exc)
            self.rollback()
    
    # Return a list of (student name, course title) tuples, one per row in Enrollments, joined with Students and Courses.
    def get_all_enrollments(self):
        # List for student names and course titles.
        student_names = []
        course_titles = []

        try:   
            # Used to retrieve all StudentID and CourseID values from Enrollment table.
            self.__cur.execute('SELECT ' \
                'EnrollmentTable.StudentID, ' \
                'EnrollmentTable.CourseID ' \
                'FROM ' \
                'EnrollmentTable')
            
            # Get the results.
            id_result = self.__cur.fetchall()

            # Loop through each ID.
            for id_ in id_result:
                student_id, course_id = list(id_)

                # Used to retrieve name from Student table and title from Course table.
                self.__cur.execute('SELECT ' \
                'StudentTable.Name, ' \
                'CourseTable.Title ' \
                'FROM ' \
                'StudentTable, CourseTable ' \
                'WHERE ' \
                'StudentID == ? AND CourseID == ?', (student_id, course_id))

                # Get the results.
                name_and_title_result = self.__cur.fetchall()

                # Add each name and title to their list.
                student_names.append(name_and_title_result[0][0])
                course_titles.append(name_and_title_result[0][1])

            # Return the lists.
            return student_names, course_titles
        except sqlite3.Error as err:
            print(err)
            self.rollback()

        return None, None

    # Returns a course title with a list of students enrolled in that course. 
    def get_students_in_course(self, course_id):
        # List to store student names.
        student_name_list = []

        try:
            # Getting the student name from Student table using student ID. 
            self.__cur.execute('SELECT Title FROM CourseTable WHERE CourseID = ?', (course_id,))
            course_title_result = self.__cur.fetchone()

            # Make sure course title isn't None.
            if course_title_result != None:
                # Getting all existing student IDs that is taking the selected course.
                self.__cur.execute('SELECT StudentID FROM EnrollmentTable WHERE CourseID = ?', (course_id,))
                student_id_results = self.__cur.fetchall()

                for student_id in student_id_results:
                    self.__cur.execute('SELECT Name FROM StudentTable WHERE StudentID = ?', (student_id[0],))
                    student_name = self.__cur.fetchone()
                    student_name_list.append(student_name[0])

                # Return course title and list of student names. 
                return course_title_result[0], student_name_list
            else:
                print("CourseID not found.")
        except sqlite3.Error as err:
            print(err)
            self.rollback()

        return None, None

    # Returns a student name with a list of course titles that student is taking.
    def get_courses_for_student(self, student_id):
        # List to store courses
        course_list = []

        try: 
            # Getting the student name from Student table using student ID. 
            self.__cur.execute('SELECT Name FROM StudentTable WHERE StudentID = ?', (student_id,))
            name_result = self.__cur.fetchone()

            # Make sure name result isn't None.
            if name_result != None:
                # Getting all existing courseIDs the student has.
                self.__cur.execute('SELECT CourseID FROM EnrollmentTable WHERE StudentID = ?', (student_id,))
                course_id_results = self.__cur.fetchall()

                for course_id in course_id_results:
                    self.__cur.execute('SELECT Title FROM CourseTable WHERE CourseID = ?', (course_id[0],))
                    course = self.__cur.fetchone()
                    course_list.append(course[0])

                # Return student name and list of courses.
                return name_result[0], course_list
            else:
                print("StudentID not found.")
        except sqlite3.Error as err:
            print(err)
            self.rollback()

        return None, None
        
    # ---------------- Transaction control ----------------

    # Commit any pending changes to the database.
    def commit(self):
        self.__conn.commit()

    # Roll back any pending, uncommitted changes to the database.
    def rollback(self):
        self.__conn.rollback()

    # Close the database connection.
    def close(self):
        self.__conn.close()
