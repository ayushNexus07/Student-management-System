# Student Database Management System

A beginner-friendly yet professional console-based application in Python that connects to a MySQL database to perform full CRUD operations on student records.

## 🧱 Features

1. **Add New Student**: Create new records with Name, Roll Number, Course, Year, and Email.
2. **View All Students**: Retrieve and display all student records formatted beautifully in the console.
3. **Search Student**: Fetch specific student details by providing their unique Roll Number.
4. **Update Student**: Modify existing student data.
5. **Delete Student**: Remove a student record safely.
6. **Error Handling**: Handles duplicated roll numbers and handles invalid input.

## 📂 Folder Structure

```
student_dbms/
│── main.py            # Main application loop and logic
│── db_config.py       # MySQL connection and initialization setup
│── requirements.txt   # Python package dependencies
│── README.md          # Project documentation
```

## 🗄️ Database Design (MySQL)

This project automatically creates the database and tables on its first run if they don't exist.
However, if you want to create them manually, here are the SQL commands:

```sql
-- Create Database
CREATE DATABASE IF NOT EXISTS student_db;

-- Switch to the newly created database
USE student_db;

-- Create Students Table
CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    roll_no VARCHAR(20) UNIQUE NOT NULL,
    course VARCHAR(50) NOT NULL,
    year INT NOT NULL,
    email VARCHAR(100) NOT NULL
);
```

## ⚙️ Prerequisites

- Python 3.7+
- MySQL Server (e.g., XAMPP, WAMP, or standalone installation)

## 🚀 How to Run the Project

**Step 1: Start your MySQL Server**
Ensure your MySQL server is running. If you are using XAMPP, open the control panel and start the MySQL module. By default, it connects to `localhost` with user `root` and no password. 
*Note: If your MySQL server requires a password, open `db_config.py` and update the `password` field.*

**Step 2: Install Dependencies**
Open a terminal in the `student_dbms` directory and install the necessary Python packages:
```bash
pip install -r requirements.txt
```

**Step 3: Run the Application**
Execute the main script:
```bash
python main.py
```

The system will automatically initialize the database, print out the queries being executed, and present you with an interactive menu. Enjoy!
