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
        student_table = '''CREATE TABLE IF NOT EXISTS StudentTable 
        (StudentID INTEGER PRIMARY KEY NOT NULL, 
        Name TEXT NOT NULL, 
        Major TEXT NOT NULL)'''
        self.__cur.execute(student_table)

        course_table = '''CREATE TABLE IF NOT EXISTS CourseTable 
        (CourseID INTEGER PRIMARY KEY NOT NULL, 
        Title TEXT NOT NULL, 
        Department TEXT  NULL, 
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

    # ---------------- Students ----------------

    # Insert a new row into the Students table using the given Student object.
    def add_student(self, student):
        self.__cur.execute('''INSERT INTO StudentTable (StudentID, Name, Major) VALUES (?, ?, ?)''', (student.get_student_id(), student.get_name(), student.get_major()))
    
    # Update the Name and Major columns of the row whose StudentID matches the given Student object.
    def update_student(self, student):
        self.__cur.execute('''UPDATE StudentTable Set Name = ? WHERE StudentID == ?''', (student.get_name(), student.get_student_id()))
        self.__cur.execute('''UPDATE StudentTable Set Major = ? WHERE StudentID == ?''', (student.get_major(), student.get_student_id()))

    # Return True if a row with this StudentID exists in Students, False otherwise.
    def student_exists(self, student_id):
        # Getting all the current existing student ID numbers from Students.
        self.__cur.execute('SELECT StudentID FROM StudentTable')
        student_id_result = self.__cur.fetchall()

        # Loop to check if the student ID exists in Students. If it does exist, return True.
        for id_ in student_id_result:
            if student_id == id_[0]:
                return True

        return False
    
    # Return a list of Student objects, one per row in Students, ordered by StudentID.
    def get_all_students(self):
        # List to store Student objects.
        student_objects = []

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

    # ---------------- Courses ----------------

    # Insert a new row into the Courses table using the given Course object.
    def add_course(self, course):
        # Insert a new row into the Courses table using the given Course object.
        self.__cur.execute('''INSERT INTO CourseTable (CourseID, Title, Department, Credits) VALUES (?, ?, ?, ?)''', (course.get_course_id(), course.get_title(), course.get_department(), course.get_credits()))

    # Update the Title, Department, and Credits columns of the row whose CourseID matches the given Course object.
    def update_course(self, course):
        self.__cur.execute('''UPDATE CourseTable SET Title = ? WHERE CourseID == ?''', (course.get_title(), course.get_course_id()))
        self.__cur.execute('''UPDATE CourseTable SET Department = ? WHERE CourseID == ?''', (course.get_department(), course.get_course_id()))
        self.__cur.execute('''UPDATE CourseTable SET Credits = ? WHERE CourseID == ?''', (course.get_credits(), course.get_course_id()))

    # Return True if a row with this CourseID exists in Courses, False otherwise.
    def course_exists(self, course_id):
        # Getting all the current existing course ID numbers from Courses.
        self.__cur.execute('SELECT CourseID FROM CourseTable')
        course_id_result = self.__cur.fetchall()

        # Loop to check if the course ID exists in Courses.
        for id_ in course_id_result:
            if course_id == id_[0]:
                return True
            
        return False
   
    # Return a list of Course objects, one per row in Courses, ordered by CourseID.
    def get_all_courses(self):
        

        # List to store Course objects. 
        course_objects = []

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

        return course_objects

    # ---------------- Enrollments ----------------

    # Insert a new row into the Enrollments table using the given Enrollment object. Then, commit immediately.
    def add_enrollment(self, enrollment):
        # Getting all Student IDs and Course IDs from Enrollment table.
        self.__cur.execute('Select StudentID, CourseID FROM EnrollmentTable')
        id_results = self.__cur.fetchall()

        # Loop through each result.
        student_id_and_course_id_exist = False
        for id_ in id_results:
            student_id, course_id = list(id_)

            # Using StudentID and CourseID from Enrollment object, check if both IDs already exist in Enrollment table. 
            if enrollment.get_student_id() == student_id and enrollment.get_course_id() == course_id:
                student_id_and_course_id_exist = True
                break

        # If both StudentID and CourseID doesn't exist, then insert Enrollment object information to Enrollment table.
        if not student_id_and_course_id_exist:
            # This is used to get the total number of rows. It will also be used to create an Enrollment ID incremented by +1 in Enrollment object. 
            self.__cur.execute('SELECT COUNT(*) from EnrollmentTable')
            size = self.__cur.fetchone()

            # Insert into Enrollment Table.
            self.__cur.execute('''INSERT INTO EnrollmentTable (EnrollmentID, StudentID, CourseID, EnrollDate) VALUES (?, ?, ?, ?)''', 
                               (int(size[0]) + 1, enrollment.get_student_id(), enrollment.get_course_id(), enrollment.get_enroll_date()))    # (int(size[0]) + 1) used for creating Enrollment ID incremented by +1

            # Commit changes.
            self.commit()
            print("Enrollment added.")
        else:
            print("Unable to add. StudentID and CourseID already exist.")
    
    # Return a list of (student name, course title) tuples, one per row in Enrollments, joined with Students and Courses.
    def get_all_enrollments(self):
        # List for student names and course titles.
        student_names = []
        course_titles = []

        # Getting all the student IDs in Enrollment table.
        self.__cur.execute('SELECT StudentID from EnrollmentTable')
        student_id_result = self.__cur.fetchall()

        # Loop through each student ID.
        for id_ in student_id_result:
            # Get student name from Student table using StudentID. 
            self.__cur.execute('SELECT Name FROM StudentTable WHERE StudentID = ?', (id_[0],))
            title = self.__cur.fetchone()
            student_names.append(title[0])
            
        # Getting all the course IDs in Enrollment table.
        self.__cur.execute('SELECT CourseID from EnrollmentTable')
        course_id_result = self.__cur.fetchall()

        # Loop through each course ID.
        for id_ in course_id_result:
            # Get course title from Course table using CourseID. 
            self.__cur.execute('SELECT Title FROM CourseTable WHERE CourseID = ?', (id_[0],))
            title = self.__cur.fetchone()
            course_titles.append(title[0])

        # Return the lists.
        return student_names, course_titles

    # Returns a course title with a list of students enrolled in that course. 
    def get_students_in_course(self, course_id):
        # List to store student names.
        student_name_list = []
        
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
        else:
            # Return None and empty list when course ID wasn't found. 
            print("Course ID not found.")
            return None, []

        # Return course title and list of student names. 
        return course_title_result[0], student_name_list

    # Returns a student name with a list of course titles that student is taking.
    def get_courses_for_student(self, student_id):
        # List to store courses
        course_list = []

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
        else:
            # Return None and empty course list when student ID wasn't found. 
            print("Student ID not found.")
            return None, []

        # Return student name and list of courses.
        return name_result[0], course_list

    # ---------------- Transaction control ----------------

    # Commit any pending changes to the database.
    def commit(self):
        self.__conn.commit()

    # Roll back any pending, uncommitted changes to the database.
    def rollback(self):
        print("Roll back still WIP.")

    # Close the database connection.
    def close(self):
        self.__conn.close()
