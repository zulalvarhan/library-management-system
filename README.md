# Library Management System

## Overview

Library Management System is a Command Line Interface (CLI) application developed using Python and SQLite. The project demonstrates the implementation of CRUD (Create, Read, Update and Delete) operations by managing books, library members and borrowing transactions.

The system was developed as part of a university Database Programming course to demonstrate database connectivity, SQL operations and modular programming using Python.

---

# Project Objectives

The objectives of this project are:

* Develop a library management application using Python.
* Connect the application to an SQLite database.
* Perform CRUD operations on multiple database tables.
* Demonstrate SQL integration within Python.
* Apply modular programming principles.
* Organize the project using Git and GitHub.

---

# Features

## Book Management

The application allows users to perform all basic CRUD operations for books.

Available operations:

* Add Book
* List Books
* Update Book
* Delete Book

Stored information:

* Book ID
* Title
* Author
* Status

---

## Member Management

The application allows CRUD operations for library members.

Available operations:

* Add Member
* List Members
* Update Member
* Delete Member

Stored information:

* Member ID
* Member Name

---

## Loan Management

The application manages borrowing records between books and members.

Available operations:

* Borrow Book
* List Loans
* Return Book
* Delete Loan

Stored information:

* Loan ID
* Book ID
* Member ID
* Loan Date
* Return Date

---

# Technologies Used

| Technology | Description                |
| ---------- | -------------------------- |
| Python 3   | Programming Language       |
| SQLite3    | Database Management System |
| SQL        | Database Query Language    |
| CLI        | Command Line Interface     |
| Git        | Version Control            |
| GitHub     | Source Code Repository     |

---

# Project Structure

```
library-management-system/
│
├── src/
│   ├── main.py
│   ├── db.py
│   ├── setup_database.py
│   ├── book_service.py
│   ├── member_service.py
│   └── loan_service.py
│
├── sql/
│   └── schema.sql
│
├── tests/
│   └── test_cases.txt
│
├── README.md
├── requirements.txt
├── .gitignore
└── library.db (generated automatically)
```

---

# Database Structure

The application uses SQLite as its database.

Three database tables are created automatically.

### Books

| Column  | Description       |
| ------- | ----------------- |
| book_id | Primary Key       |
| title   | Book Title        |
| author  | Book Author       |
| status  | Book Availability |

### Members

| Column    | Description |
| --------- | ----------- |
| member_id | Primary Key |
| name      | Member Name |

### Loans

| Column      | Description      |
| ----------- | ---------------- |
| loan_id     | Primary Key      |
| book_id     | Borrowed Book    |
| member_id   | Borrowing Member |
| loan_date   | Borrow Date      |
| return_date | Return Date      |

---

# Installation

### 1. Clone the repository

```bash
git clone https://github.com/USERNAME/library-management-system.git
```

Replace **USERNAME** with your own GitHub username.

### 2. Open the project folder

```bash
cd library-management-system
```

### 3. Create the database

```bash
python src/setup_database.py
```

This command automatically creates a new SQLite database named **library.db**.

### 4. Run the application

```bash
python src/main.py
```

---

# Application Menu

```
========== LIBRARY MANAGEMENT SYSTEM ==========

BOOK OPERATIONS

1. Add Book
2. List Books
3. Update Book
4. Delete Book

MEMBER OPERATIONS

5. Add Member
6. List Members
7. Update Member
8. Delete Member

LOAN OPERATIONS

9. Borrow Book
10. List Loans
11. Return Book
12. Delete Loan

13. Exit
```

---

# Example Workflow

A typical usage scenario:

1. Start the application.
2. Add one or more books.
3. Register a library member.
4. Borrow a book.
5. Display loan records.
6. Return the borrowed book.
7. Delete records if necessary.
8. Exit the application.

---

# Design Architecture

The project follows a modular software architecture.

| File              | Responsibility          |
| ----------------- | ----------------------- |
| main.py           | User interface and menu |
| db.py             | Database connection     |
| setup_database.py | Database creation       |
| book_service.py   | Book CRUD operations    |
| member_service.py | Member CRUD operations  |
| loan_service.py   | Loan CRUD operations    |

Separating the project into modules improves readability, maintainability and scalability.

---

# Test Cases

Manual test scenarios are provided in:

```
tests/test_cases.txt
```

The document includes tests for:

* Book CRUD Operations
* Member CRUD Operations
* Loan CRUD Operations

---

# Database Initialization

The database file **library.db** is intentionally excluded from the GitHub repository.

Every user can generate a clean database locally by running:

```bash
python src/setup_database.py
```

This ensures that everyone starts with an empty database.

---

# Future Improvements

Possible future enhancements include:

* Graphical User Interface (GUI)
* Book search functionality
* Advanced filtering
* Reporting module
* Fine management
* User authentication
* Reservation system

These features are outside the scope of the current version.

---

# Learning Outcomes

This project demonstrates practical experience with:

* Python Programming
* SQLite Database Management
* SQL Queries
* CRUD Operations
* Modular Programming
* Database Connectivity
* Git Version Control
* GitHub Repository Management

---

# Notes

* This project uses Python's built-in **sqlite3** library.
* No external Python packages are required.
* The SQLite database is generated automatically.
* The project is intended for educational purposes.

---

# Author

**Sevde Zülal Varhan**

Computer Engineering Student

OSTİM Technical University

---

# License

This project was developed for educational purposes as part of a university Database Programming course.

The source code is intended for academic and learning purposes.
