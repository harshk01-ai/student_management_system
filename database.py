import mysql.connector


conn = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="Harsh@2002",   # XAMPP default password is empty
    database="student_db"
)

# create cursor
cursor = conn.cursor()




# Add Student
def add_student():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course: ")

    sql = "INSERT INTO students (name, age, course) VALUES (%s, %s, %s)"
    values = (name, age, course)

    cursor.execute(sql, values)
    conn.commit()

    print("Student Added Successfully!")

# View Students
def view_students():
    cursor.execute("SELECT * FROM students")

    records = cursor.fetchall()

    print("\n--- Student Records ---")

    for row in records:
        print(row)

# Update Student
def update_student():
    student_id = int(input("Enter Student ID: "))
    new_course = input("Enter New Course: ")

    sql = "UPDATE students SET course=%s WHERE id=%s"

    cursor.execute(sql, (new_course, student_id))
    conn.commit()

    print("Student Updated Successfully!")

# Delete Student
def delete_student():
    student_id = int(input("Enter Student ID: "))

    sql = "DELETE FROM students WHERE id=%s"

    cursor.execute(sql, (student_id,))
    conn.commit()

    print("Student Deleted Successfully!")

# Search Student
def search_student():
    name = input("Enter Student Name: ")

    sql = "SELECT * FROM students WHERE name=%s"

    cursor.execute(sql, (name,))

    result = cursor.fetchall()

    for row in result:
        print(row)

# Menu
while True:
    print("""
===== STUDENT MANAGEMENT SYSTEM =====

1. Add Student
2. View Students
3. Update Student
4. Delete Student
5. Search Student
6. Exit
""")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()

    elif choice == "5":
        search_student()

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")

conn.close()
