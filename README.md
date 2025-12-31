📚 Student Management System (Python + MySQL)

A simple yet structured Student Management System built with Python and MySQL, focused on practicing real-world database operations like input validation, CRUD actions, and relational data handling.

This project is designed to move beyond toy examples and reflect how backend logic actually works in practice.

🚀 Features

✅ Add students with validated inputs (ID, name, email, DOB)

✅ Add courses with credits

✅ Enroll students into courses with grades

✅ Update student records by ID, name, or email

✅ Delete student records safely

✅ Input validation for:

Integers

Strings

Email format (regex)

Date of birth (no future dates)

✅ Environment variable support using .env

🛠️ Tech Stack

Python 3

MySQL

mysql-connector-python

python-dotenv

Regex & datetime for validation

🗂️ Database Schema

Tables used:

student_info

course

enrollmets (many-to-many relationship)

This structure follows proper relational database design principles.

⚙️ Setup Instructions

Clone the repository

git clone https://github.com/yourusername/student-management-system.git


Install dependencies

pip install mysql-connector-python python-dotenv


Create a .env file

host=localhost
user=your_mysql_user
password=your_mysql_password
database=your_database_name


Run the program

python main.py

🧠 What This Project Demonstrates

Practical use of SQL with Python

Clean function-based architecture

Defensive programming & input validation

Real CRUD workflows (not just inserts)

Scalable logic for future expansion (GPA, reports, UI, API)

🔮 Possible Improvements

GPA calculation using SQL AVG()

Role-based access (admin / user)

Flask or FastAPI REST API

Web or desktop UI

Transaction handling & rollback

Logging and error tracking

🤝 Contribution

This is a learning-focused project.
Feel free to fork, experiment, break things, and improve it.
