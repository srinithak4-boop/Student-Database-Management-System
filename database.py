import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="student_db"
)

cursor = conn.cursor()


# Add Student
def add_student(name, age, course, email):

    query = """
    INSERT INTO students(name, age, course, email)
    VALUES(%s, %s, %s, %s)
    """

    values = (name, age, course, email)

    cursor.execute(query, values)
    conn.commit()

    print("Student Added Successfully!")


# View Students
def view_students():

    cursor.execute("SELECT * FROM students")

    records = cursor.fetchall()

    print("\n--- STUDENT RECORDS ---")

    for row in records:
        print(row)


# Search Student
def search_student(student_id):

    query = "SELECT * FROM students WHERE id=%s"

    cursor.execute(query, (student_id,))

    record = cursor.fetchone()

    if record:
        print(record)
    else:
        print("Student Not Found!")


# Update Student
def update_student(student_id, name, age, course, email):

    query = """
    UPDATE students
    SET name=%s, age=%s, course=%s, email=%s
    WHERE id=%s
    """

    values = (name, age, course, email, student_id)

    cursor.execute(query, values)
    conn.commit()

    print("Student Updated Successfully!")


# Delete Student
def delete_student(student_id):

    query = "DELETE FROM students WHERE id=%s"

    cursor.execute(query, (student_id,))
    conn.commit()

    print("Student Deleted Successfully!")