# Student Management System

## 1. Project Overview

The Student Management System is a command-line application developed using Python and SQLite. It is designed to manage student records efficiently through a simple menu-driven interface.

The application allows users to add new student records, view all students, search for a particular student, update existing information, and delete student records.

The project uses Python's built-in SQLite3 module to store and manage student information in a database.

## 2. Objectives

The main objectives of this project are:

- To develop a simple student record management application.
- To perform CRUD operations using Python and SQLite.
- To understand database connectivity using Python.
- To implement input validation and exception handling.
- To prevent duplicate student email addresses.
- To understand how to organize and manage a Python project.
- To practice version control using Git and GitHub.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| SQLite | Database management |
| SQL | Database operations |
| VS Code | Code editor |
| Git | Version control |
| GitHub | Source code hosting |

## 4. Project Features

### 1. Add Student
- Accepts student details such as name, age, course, and email.
- Stores student information in the SQLite database.
- Automatically generates a unique student ID.
- Prevents duplicate email addresses.

### 2. View All Students
- Displays all student records stored in the database.
- Shows student ID, name, age, course, and email.

### 3. Search Student
- Searches for a student using their unique ID.
- Displays the student's information if the record exists.
- Displays an appropriate message if the student is not found.

### 4. Update Student
- Allows users to modify existing student information.
- Updates the selected student's details in the database.
- Checks whether the student ID exists before updating.

### 5. Delete Student
- Deletes a student record using the student ID.
- Checks whether the record exists before deletion.
- Displays a confirmation message after successful deletion.

### 6. Input Validation
- Checks whether the age is a valid number.
- Prevents invalid ages such as zero, negative values, or values greater than 120.
- Validates email format.
- Prevents duplicate email addresses.

### 7. Exception Handling
- Handles invalid numerical input using `try-except`.
- Handles duplicate email errors using SQLite integrity exception handling.
- Displays appropriate error messages instead of terminating the application unexpectedly.

## 5. Project Structure

The project is organized into separate Python files to make the code easier to understand and maintain.

```text
Student-Management-System/
│
├── database.py
├── student.py
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── students.db
│
└── tests/
    └── test_report.md
```

**File descriptions:**

- `database.py` – Handles SQLite database connection and table creation.
- `student.py` – Contains student-related functions such as add, view, search, update, and delete.
- `main.py` – Contains the main menu-driven application.
- `requirements.txt` – Lists project dependencies.
- `README.md` – Contains project documentation.
- `.gitignore` – Specifies files and folders that should not be uploaded to GitHub.
- `students.db` – SQLite database file generated when the application runs.
- `tests/test_report.md` – Contains the manual testing report.

The database file is generated locally and excluded from GitHub using `.gitignore`.

## 6. Step-by-Step Project Development

### Step 1: Project Setup

1. Created a project folder named `Student-Management-System`.
2. Opened the project folder in Visual Studio Code.
3. Created a Python virtual environment.

Command:

```bash
python -m venv venv
```

4. Activated the virtual environment in Windows PowerShell.

```powershell
.\venv\Scripts\Activate.ps1
```

5. Created the required project files:
   - `database.py`
   - `student.py`
   - `main.py`
   - `requirements.txt`
   - `README.md`
   - `.gitignore`

### Step 2: Database Creation

1. Created `database.py`.
2. Imported the SQLite3 module.

```python
import sqlite3
```

3. Created a database connection function using `sqlite3.connect()`.

```python
def connect_db():
    conn = sqlite3.connect("students.db")
    return conn
```

4. Created a function named `create_table()`.
5. Used SQL `CREATE TABLE IF NOT EXISTS` to create the students table.

The table contains the following columns:

| Column | Data Type | Description |
|---|---|---|
| id | INTEGER | Primary key with auto-increment |
| name | TEXT | Student name |
| age | INTEGER | Student age |
| course | TEXT | Student course |
| email | TEXT | Unique student email |

6. Used `commit()` to save database changes.
7. Used `close()` to close the database connection.

### Step 3: Student Operations

1. Created `student.py`.
2. Imported the required modules and database connection function.

```python
import sqlite3
import re
from database import connect_db
```

3. Created separate functions for each student operation.

The functions implemented are:

- `add_student()`
- `view_students()`
- `search_student()`
- `update_student()`
- `delete_student()`

4. Used SQL queries to perform database operations.

Examples of SQL operations:

```sql
INSERT INTO students
(name, age, course, email)
VALUES (?, ?, ?, ?);
```

```sql
SELECT * FROM students;
```

```sql
SELECT * FROM students WHERE id = ?;
```

```sql
UPDATE students
SET name = ?, age = ?, course = ?, email = ?
WHERE id = ?;
```

```sql
DELETE FROM students WHERE id = ?;
```

5. Used parameterized queries with `?` placeholders to safely pass user input into SQL statements.

### Step 4: Input Validation

Input validation was implemented to ensure that users enter valid information.

**Age validation:**

- Converts the entered age into an integer.
- Checks that the age is greater than zero and not greater than 120.
- Handles non-numeric input using `ValueError`.

**Email validation:**

- Uses Python's `re` module.
- Checks the email against a regular expression.
- Requests the user to enter the email again if the format is invalid.

### Step 5: Exception Handling

Exception handling was added to manage errors during application execution.

- `ValueError` handles invalid age input.
- `sqlite3.IntegrityError` handles duplicate email entries and other database integrity violations.
- Appropriate messages are displayed to the user when an operation cannot be completed.

### Step 6: Creating the Main Menu

1. Created `main.py`.
2. Imported the database creation function and student operation functions.
3. Created a `main()` function.
4. Called `create_table()` when the application starts.
5. Used a `while` loop to display the menu continuously.
6. Used conditional statements to execute the selected operation.

The menu provides these options:

```text
================================
     STUDENT MANAGEMENT SYSTEM
================================

1. Add Student
2. View All Students
3. Search Student
4. Update Student
5. Delete Student
6. Exit

Enter your choice:
```

7. Used `if-elif-else` statements to process the user's choice.
8. Used `break` to exit the application when the user selects Exit.

### Step 7: Running the Application

Opened the VS Code terminal, activated the virtual environment, and executed:

```bash
python main.py
```

The application creates the database table if it does not already exist and displays the main menu.

### Step 8: Manual Testing

After implementing the features, manual testing was performed to verify the application's functionality.

The following test cases were checked:

| Test Case | Expected Result |
|---|---|
| Add valid student | Student added successfully |
| Add duplicate email | Error message displayed |
| View records | All student records displayed |
| Search existing ID | Student details displayed |
| Search invalid ID | Student not found |
| Update existing student | Student information updated |
| Delete existing student | Student record deleted |
| Enter invalid age | Validation message displayed |
| Enter invalid menu choice | Invalid choice message displayed |

A manual testing report was created in the `tests` folder.

## 7. How to Run the Project

### Prerequisites

- Python installed on your computer.
- Visual Studio Code or another Python-supported editor.
- Git (optional, for version control).

### Installation and Execution

**Step 1: Clone the repository**

```bash
git clone https://github.com/wtanvi/Student-Management-System.git
```

**Step 2: Open the project folder**

```bash
cd Student-Management-System
```

**Step 3: Create a virtual environment**

```bash
python -m venv venv
```

**Step 4: Activate the virtual environment**

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

**Step 5: Run the application**

```bash
python main.py
```

No external Python packages are required because the project uses Python's built-in modules.

## 8. Database Information

The project uses SQLite as its database.

Database name: `students.db`

Table name: `students`

The database stores the following student information:

- Student ID
- Student Name
- Age
- Course
- Email

The student ID is automatically generated using SQLite's `AUTOINCREMENT` feature.

## 9. Testing

Testing was performed to verify the main functionalities of the application.

**Testing approach:** Manual Testing

**Testing environment:**
- Operating System: Windows
- Programming Language: Python
- Database: SQLite
- IDE: Visual Studio Code

The manual testing results are documented in `tests/test_report.md`.

## 10. Version Control Using Git and GitHub

Git and GitHub were used to maintain the project's source code and track development progress.

The following Git commands were used:

**Initialize Git:**

```bash
git init
```

**Add files:**

```bash
git add .
```

**Commit changes:**

```bash
git commit -m "Initial project setup"
```

**Connect the GitHub repository:**

```bash
git remote add origin https://github.com/wtanvi/Student-Management-System.git
```

**Push the project to GitHub:**

```bash
git push -u origin main
```

Additional changes were committed and pushed as the project developed.

## 11. Learning Outcomes

Through this project, I gained practical experience in:

- Python programming and functions.
- Working with SQLite databases.
- Writing SQL queries.
- Performing CRUD operations.
- Database connectivity.
- Input validation using regular expressions.
- Exception handling.
- Creating menu-driven command-line applications.
- Manual software testing.
- Using Git and GitHub for version control.

## 12. Future Enhancements

The project can be improved further by adding:

- Automated testing using Python's `unittest` framework.
- Student login and authentication.
- Search by student name or course.
- Exporting student records to CSV or Excel.
- A graphical user interface using Tkinter.
- Improved data validation and error handling.

## 13. Conclusion

The Student Management System successfully demonstrates how Python and SQLite can be used together to develop a simple database-driven application.

It provides essential student record management features through a command-line interface and demonstrates practical knowledge of Python programming, SQL, CRUD operations, exception handling, input validation, and manual testing.

**GitHub Repository:**  
https://github.com/wtanvi/Student-Management-System