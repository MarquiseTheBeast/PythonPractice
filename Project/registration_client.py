import sqlite3
import pickle   # I decided to use pickle in data_loader.py instead.
import datetime
import os

from registration_database import RegistrationDatabase
from data_loader import DataLoader
from enrollment import Enrollment

# Constant choice variables.
ENROLL_STUDENT_SELECTION = 1
VIEW_ALL_STUDENTS_SELECTION = 2
VIEW_ALL_COURSES_SELECTION = 3
VIEW_ALL_ENROLLMENTS_SELECTION = 4
VIEW_ALL_STUDENTS_IN_COURSE_SELECTION = 5
VIEW_ALL_COURSES_FOR_STUDENT_SELECTION = 6
EXIT_SELECTION = 7

# This will be used for reading files in the folder.
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REGISTRATION_FILE_NAME = os.path.join(SCRIPT_DIR, 'registration.db')
STUDENTS_FILE_NAME = os.path.join(SCRIPT_DIR, 'data/students.dat')
COURSES_FILE_NAME = os.path.join(SCRIPT_DIR, 'data/courses.dat')


def main():
    # Create the RegistrationDatabase and DataLoader objects
    # Load courses and students data from files to the tables
    # Create a menu loop to allow the user various kinds of operation until exits.

    # Create RegistrationDatabase object. 
    # The file 'registration.db' will also be created in the same folder as the scripts if file doesn't exist.
    registration_database = RegistrationDatabase(REGISTRATION_FILE_NAME)

    # Create Dataloader object.
    data_loader = DataLoader(registration_database)

    # Load students and courses data.
    load_students(data_loader, registration_database)
    load_courses(data_loader, registration_database)

    # Loop until user exits
    is_running = True
    while is_running:
        try:
            # Display menu.
            display_menu()

            # Enter choice.
            selection_input = int(input("\nEnter your choice: "))
    
            if selection_input == ENROLL_STUDENT_SELECTION:
                enroll_student(registration_database)
            elif selection_input == VIEW_ALL_STUDENTS_SELECTION:
                view_all_students(registration_database)
            elif selection_input == VIEW_ALL_COURSES_SELECTION:
                view_all_courses(registration_database)
            elif selection_input == VIEW_ALL_ENROLLMENTS_SELECTION:
                view_all_enrollments(registration_database)
            elif selection_input == VIEW_ALL_STUDENTS_IN_COURSE_SELECTION:
                view_students_in_course(registration_database)
            elif selection_input == VIEW_ALL_COURSES_FOR_STUDENT_SELECTION:
                view_courses_for_student(registration_database)
            elif selection_input == EXIT_SELECTION:
                registration_database.close()
                is_running = False
                print("Goodbye!")
            else:
                print("Invalid input selection.\n")
        except ValueError:
            print("Error. Please try again. Input must be an integer.\n")


def display_menu():
    # Print the numbered menu of available actions.
    print("\n----- College Registration Menu -----\n" \
    "1. Enroll a Student in a Course\n" \
    "2. View All Students\n" \
    "3. View All Courses\n" \
    "4. View All Enrollments\n" \
    "5. View All Students in a Course\n" \
    "6. View All Courses for a Student\n" \
    "7. Exit")


def read_int(prompt):
    # A utility function shared by all worker function for interger reading and validation.
    # Prompt the user for input and retu7rn it as an int, or None if invalid.

    return None
    pass

# Load STUDENTS_FILE through loader. Print how many records were added and updated.
def load_students(loader, db):
    # If any error occurs, rollback any uncommitted changes in the database.
    try:
        inserted_count, updated_count = loader.load_students(STUDENTS_FILE_NAME)
        
        print(f"{inserted_count} new student record(s) added, {updated_count} existing record(s) updated.")
    except sqlite3.Error as error:
        print(error)
        db.rollback()
    except Exception as exc:
        print(exc)
        db.rollback()
    except FileNotFoundError as file_not_found_error:
        print(file_not_found_error)
        db.rollback()

# Load COURSES_FILE through loader. Print how many records were added and updated.
def load_courses(loader, db):
    # If any error occurs, rollback any uncommitted changes in the database.
    try:
        inserted_count, updated_count = loader.load_courses(COURSES_FILE_NAME)
        
        print(f"{inserted_count} new courses record(s) added, {updated_count} existing record(s) updated.")
    except sqlite3.Error as error:
        print(error)
        db.rollback()
    except Exception as exc:
        print(exc)
        db.rollback()
    except FileNotFoundError as file_not_found_error:
        print(file_not_found_error)
        db.rollback()

# Enrolling a student.
def enroll_student(db):
    try: 
        # Print all currnet students and courses. 
        view_all_students(db)
        view_all_courses(db)

        # Prompted to enter student ID and course ID. 
        student_id_input = int(input("\nEnter StudentID: "))
        course_id_input = int(input("Enter CourseID: "))

        # Checks if student ID and course ID exists.
        does_student_id_exist = db.student_exists(student_id_input)
        does_course_id_exist = db.course_exists(course_id_input)

        # When both student ID and course ID exists, then add enrollment.
        if does_student_id_exist and does_course_id_exist:
            # Creating the enrollment date using the current date (MM/DD/YYYY) from datetable.
            current_date = datetime.datetime.now()
            new_enrollment_date = f"{current_date.month}/{str(current_date.day)}/{str(current_date.year)}"

            # Create new Enrollment object and add to Enrollment table.
            enrollment_object = Enrollment(0, student_id_input, course_id_input, new_enrollment_date)
            db.add_enrollment(enrollment_object)
        else:
            print("Cannot enroll. StudentID and/or CourseID doesn't exist.")
    except ValueError: 
        print("Error: Invalid input.")
        db.rollback()
    except sqlite3.Error as error:
        print(error)
        db.rollback()
    
# Print every student in the database.
def view_all_students(db):
    # Get the list of Student objects.
    students = db.get_all_students()

    # Print each student of their ID, name, and major.
    print("\n--- Students ---")
    for student in students:
        print(f"ID: {student.get_student_id()}, Name: {student.get_name()}, Major: {student.get_major()}")
    print("----------------")

# Print every course in the database.
def view_all_courses(db):
    # Get the list of Course objects.
    courses = db.get_all_courses()

    # Print each course with its ID, title, department, and credits.
    print("\n--- Courses ---")
    for course in courses:
        print(f"ID: {course.get_course_id()}, Title: {course.get_title()}, Dept: {course.get_department()}, Credits: {course.get_credits()}")
    print("----------------")

# Print every enrollment as "Student: ...   Course: ...".
def view_all_enrollments(db):
    # Getting the list of students and courses from Enrollments. 
    students, courses = db.get_all_enrollments()

    # Print each student and their enrolled course.
    print("\nAll Enrollments:")
    for i in range(len(students)):
        print(f"Student: {students[i]:15}\t\tCourse: {courses[i]}")

# Print every student enrolled in a selected course.
def view_students_in_course(db):
    # Print all courses.from database.  
    view_all_courses(db)

    try:
        # Prompted to enter course ID.
        course_id_input = int(input("\nEnter CourseID: "))

        # Get the couse title and list of student names.
        course_title, student_name_list = db.get_students_in_course(course_id_input)

        # Print all students that are taking the course title.
        if course_title != None:
            print(f"\nStudents Taking This Course:\nCourse: {course_title}")
            for name in student_name_list:
                print(f"- {name}")
    except ValueError:
        print("Error: Invalid input.")

# Print all courses the selec ted student is enrolled in.
def view_courses_for_student(db):
    # Print all students. 
    view_all_students(db)

    try:   
        # Prompted to enter student ID.
        student_id_input = int(input("\nEnter StudentID: "))

        # Get the student name and list of course titles.
        student_name, course_list = db.get_courses_for_student(student_id_input)

        # Print all course titles the student is taking.
        if student_name != None:
            print(f"\nCourses for Student:\nStudent: {student_name}")
            for course in course_list:
                print(f"- {course}")
    except ValueError:
        print("Error: Invalid input.\n")

# Execute the main function.
if __name__ == '__main__':
    main()
