import mysql.connector
from mysql.connector import Error

def get_connection():
    """
    Establishes and returns a connection to the MySQL database.
    Update the host, user, and password according to your MySQL server setup.
    """
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='ayush5052',  # Leave empty or change based on your config
            database='student_db'
        )
        if connection.is_connected():
            return connection
    except Error as e:
        print(f"Error connecting to MySQL Database: {e}")
        return None

def initialize_database():
    """
    Helper to initialize the database and table if they do not exist.
    """
    try:
        # Connect without database specified first to create it if missing
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='ayush5052'
        )
        if connection.is_connected():
            cursor = connection.cursor()
            cursor.execute("CREATE DATABASE IF NOT EXISTS student_db")
            cursor.execute("USE student_db")
            
            create_table_query = """
            CREATE TABLE IF NOT EXISTS students (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                roll_no VARCHAR(20) UNIQUE NOT NULL,
                course VARCHAR(50) NOT NULL,
                year INT NOT NULL,
                email VARCHAR(100) NOT NULL
            )
            """
            cursor.execute(create_table_query)
            connection.commit()
            cursor.close()
            connection.close()
    except Error as e:
        print(f"Error initializing database: {e}")
