# Student Database Management System

A simple Student Database Management System built using Python and MySQL.  
This project allows users to add, view, search, update, and delete student records from a MySQL database.

---

## Features

- Add Student
- View Students
- Search Student
- Update Student
- Delete Student
- MySQL Database Connectivity
- Menu-driven Console Application

---

## Technologies Used

- Python
- MySQL
- mysql-connector-python
- VS Code

---

## Project Structure

student_database/
│
├── main.py
├── database.py
├── student_db.sql
└── README.md

---

## Database Setup

Run the following SQL commands in MySQL:

```sql
CREATE DATABASE student_db;

USE student_db;

CREATE TABLE students(
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    age INT,
    course VARCHAR(100),
    email VARCHAR(100)
);