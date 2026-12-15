
from database import connect_db

def add_student():
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    course = input("Enter course: ")
    email = input("Enter email: ")

    conn = connect_db()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO students (name, age, course, email)
            VALUES (?, ?, ?, ?)
        """, (name, age, course, email))

        conn.commit()
        print("Student added successfully!")

    except Exception as e:
        print("Error:", e)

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

    name = input("Enter new name: ")
    age = int(input("Enter new age: "))
    course = input("Enter new course: ")
    email = input("Enter new email: ")

    conn = connect_db()
    cursor = conn.cursor()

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

    conn.close()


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