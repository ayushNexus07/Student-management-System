import sys
import mysql.connector
from mysql.connector import Error
from db_config import get_connection, initialize_database

def add_student():
    print("\n--- Add New Student ---")
    name = input("Enter Student Name: ").strip()
    roll_no = input("Enter Roll Number: ").strip()
    course = input("Enter Course: ").strip()
    
    try:
        year = int(input("Enter Year (e.g., 1, 2, 3, 4): ").strip())
    except ValueError:
        print("Error: Year must be an integer.")
        return

    email = input("Enter Email: ").strip()

    if not all([name, roll_no, course, email]):
        print("Error: All fields are required.")
        return

    connection = get_connection()
    if connection is None:
        return

    try:
        cursor = connection.cursor()
        # Using parameterized query to prevent SQL injection
        query = "INSERT INTO students (name, roll_no, course, year, email) VALUES (%s, %s, %s, %s, %s)"
        values = (name, roll_no, course, year, email)
        
        print(f"\n[Executing Query]: {query} with values {values}")
        cursor.execute(query, values)
        connection.commit()
        
        print(f"\nSuccess! Student '{name}' added successfully.")
        
    except Error as e:
        if e.errno == 1062: # Duplicate entry error code
            print(f"\nError: A student with Roll Number '{roll_no}' already exists.")
        else:
            print(f"\nDatabase Error: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def view_all_students():
    print("\n--- View All Students ---")
    connection = get_connection()
    if connection is None:
        return

    try:
        cursor = connection.cursor(dictionary=True)
        query = "SELECT * FROM students"
        
        print(f"\n[Executing Query]: {query}")
        cursor.execute(query)
        students = cursor.fetchall()

        if not students:
            print("\nNo student records found in the database.")
            return

        print("\n{:<5} | {:<20} | {:<15} | {:<15} | {:<6} | {:<25}".format("ID", "Name", "Roll No", "Course", "Year", "Email"))
        print("-" * 100)
        for student in students:
            print("{:<5} | {:<20} | {:<15} | {:<15} | {:<6} | {:<25}".format(
                student['id'], student['name'], student['roll_no'], student['course'], student['year'], student['email']
            ))
            
    except Error as e:
        print(f"\nDatabase Error: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def search_student():
    print("\n--- Search Student ---")
    roll_no = input("Enter Roll Number to search: ").strip()

    connection = get_connection()
    if connection is None:
        return

    try:
        cursor = connection.cursor(dictionary=True)
        query = "SELECT * FROM students WHERE roll_no = %s"
        
        print(f"\n[Executing Query]: {query} with value ('{roll_no}',)")
        cursor.execute(query, (roll_no,))
        student = cursor.fetchone()

        if student:
            print("\n--- Student Found ---")
            print(f"ID       : {student['id']}")
            print(f"Name     : {student['name']}")
            print(f"Roll No  : {student['roll_no']}")
            print(f"Course   : {student['course']}")
            print(f"Year     : {student['year']}")
            print(f"Email    : {student['email']}")
        else:
            print(f"\nNo student found with Roll Number '{roll_no}'.")

    except Error as e:
        print(f"\nDatabase Error: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def update_student():
    print("\n--- Update Student Details ---")
    roll_no = input("Enter Roll Number of the student to update: ").strip()

    connection = get_connection()
    if connection is None:
        return

    try:
        cursor = connection.cursor(dictionary=True)
        # First check if the student exists
        check_query = "SELECT * FROM students WHERE roll_no = %s"
        cursor.execute(check_query, (roll_no,))
        student = cursor.fetchone()

        if not student:
            print(f"\nError: No student found with Roll Number '{roll_no}'.")
            return

        print(f"\nFound Student: {student['name']} (Roll No: {student['roll_no']})")
        print("Leave the field blank and press Enter if you do not want to change it.")
        
        new_name = input(f"Enter new name [{student['name']}]: ").strip() or student['name']
        new_course = input(f"Enter new course [{student['course']}]: ").strip() or student['course']
        
        try:
            new_year_input = input(f"Enter new year [{student['year']}]: ").strip()
            new_year = int(new_year_input) if new_year_input else student['year']
        except ValueError:
            print("\nError: Year must be an integer. Update cancelled.")
            return

        new_email = input(f"Enter new email [{student['email']}]: ").strip() or student['email']

        update_query = "UPDATE students SET name = %s, course = %s, year = %s, email = %s WHERE roll_no = %s"
        values = (new_name, new_course, new_year, new_email, roll_no)
        
        print(f"\n[Executing Query]: {update_query} with values {values}")
        cursor.execute(update_query, values)
        connection.commit()
        
        print("\nSuccess! Student details updated successfully.")

    except Error as e:
        print(f"\nDatabase Error: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def delete_student():
    print("\n--- Delete Student Record ---")
    roll_no = input("Enter Roll Number of the student to delete: ").strip()

    connection = get_connection()
    if connection is None:
        return

    try:
        cursor = connection.cursor()
        
        # Check if student exists
        check_query = "SELECT name FROM students WHERE roll_no = %s"
        cursor.execute(check_query, (roll_no,))
        result = cursor.fetchone()
        
        if not result:
            print(f"\nError: No student found with Roll Number '{roll_no}'.")
            return
            
        confirm = input(f"Are you sure you want to delete student '{result[0]}' (Roll No: {roll_no})? (y/n): ").strip().lower()
        if confirm != 'y':
            print("\nDeletion cancelled.")
            return

        delete_query = "DELETE FROM students WHERE roll_no = %s"
        print(f"\n[Executing Query]: {delete_query} with value ('{roll_no}',)")
        cursor.execute(delete_query, (roll_no,))
        connection.commit()
        
        print("\nSuccess! Student record deleted successfully.")

    except Error as e:
        print(f"\nDatabase Error: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def main_menu():
    while True:
        print("\n" + "="*50)
        print("  STUDENT DATABASE MANAGEMENT SYSTEM")
        print("="*50)
        print("  1. Add New Student")
        print("  2. View All Students")
        print("  3. Search Student by Roll Number")
        print("  4. Update Student Details")
        print("  5. Delete Student Record")
        print("  6. Exit Program")
        print("="*50)

        choice = input("Enter your choice (1-6): ").strip()

        if choice == '1':
            add_student()
        elif choice == '2':
            view_all_students()
        elif choice == '3':
            search_student()
        elif choice == '4':
            update_student()
        elif choice == '5':
            delete_student()
        elif choice == '6':
            print("\nExiting the program. Thank you for using Student DBMS!")
            sys.exit(0)
        else:
            print("\nInvalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    # Ensure database and table are created before running
    print("Initializing system...")
    initialize_database()
    main_menu()
