# Expense-Tracker-APP-oops-
Developed a Python-based Expense Tracker using OOP principles and SQLite3. Implemented user registration, login, and account management, along with complete CRUD operations to add, display, update, and delete expenses with user-specific data management.
# Expense Tracker Application

## Project Overview
The Expense Tracker is a Python-based application developed using **Object-Oriented Programming (OOP)** principles. It helps users manage their personal expenses through account management and expense tracking functionalities. SQLite3 is used for persistent data storage.

## Key Features
- **Account Management:** User registration, login, username modification, and password modification.
- **Expense Management:** Add, display, update, and delete expenses.
- **User-Specific Data:** Each user can access and manage only their own expenses.
- **Database Integration:** SQLite3 for storing user accounts and expense records.

## OOP Concepts
The application uses Python classes and objects to organize account and expense management functionalities, promoting modularity, reusability, and maintainability.

## Database Design

The application contains two tables:

### 1. UserAccount
| Field | Description |
|---|---|
| userId | Primary Key, Auto Increment |
| username | Unique, Not Null |
| password | Not Null |

### 2. Expenses
| Field | Description |
|---|---|
| expenseId | Primary Key, Auto Increment |
| userId | Foreign Key referencing UserAccount |
| amount | Not Null |
| purpose | Optional |
| date | Optional |
| time | Optional |

### Database Relationship
The application follows a **One-to-Many (1:N) relationship** between UserAccount and Expenses. One user can have multiple expenses, while each expense belongs to one user.

## Technologies Used
- Python
- Object-Oriented Programming (OOP)
- SQLite3
- SQL

## Current Project Status
Implemented database integration, account management, and complete expense CRUD operations (Create, Read, Update, Delete).

## Future Enhancements
- Improved input validation and security.
- Expense categorization and analytics.
- Frontend integration.
- Cloud deployment.