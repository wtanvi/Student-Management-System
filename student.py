
import sqlite3
import re
from database import connect_db


def add_student():
    name = input("Enter student name: ").strip()
    age = get_valid_age()
    course = input("Enter course: ").strip()
    email = get_valid_email()

    conn = connect_db()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO students (name, age, course, email)
            VALUES (?, ?, ?, ?)
        """, (name, age, course, email))

        conn.commit()
        print("Student added successfully!")

    except sqlite3.IntegrityError:
        print("Error: This email is already registered.")

    finally:
        conn.close()


def view_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if students:
        print("\n----- Student Records -----")

        for student in students:
            print(student)

    else:
        print("No student records found.")

    conn.close()


def search_student():
    student_id = input("Enter student ID: ")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        print("\nStudent Found:")
        print(student)

    else:
        print("Student not found.")

    conn.close()



def update_student():
    student_id = input("Enter student ID: ")

    name = input("Enter new name: ").strip()
    age = get_valid_age()
    course = input("Enter new course: ").strip()
    email = get_valid_email()

    conn = connect_db()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            UPDATE students
            SET name = ?, age = ?, course = ?, email = ?
            WHERE id = ?
        """, (name, age, course, email, student_id))

        conn.commit()

        if cursor.rowcount > 0:
            print("Student updated successfully!")
        else:
            print("Student not found.")

    except sqlite3.IntegrityError:
        print("Error: This email is already registered.")

    finally:
        conn.close()


def get_valid_age():
    while True:
        try:
            age = int(input("Enter student age: "))

            if age <= 0 or age > 120:
                print("Please enter a valid age.")
            else:
                return age

        except ValueError:
            print("Age must be a number. Try again.")

def delete_student():
    student_id = input("Enter student ID: ")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found.")

    conn.close()

def get_valid_email():
    while True:
        email = input("Enter email: ").strip()

        pattern = r'^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}$'

        if re.match(pattern, email):
            return email
        else:
            print("Invalid email format. Try again.")