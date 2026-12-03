import sqlite3

conn = sqlite3.connect("expense_tracker.db")
conn.execute("PRAGMA foreign_keys = ON")
cursor = conn.cursor()


def createTables():

    print("Database Connected Successfully")

    # ACCOUNT TABLE
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS userAccount (
            userId INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    # EXPENSES TABLE
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Expenses (
            expenseId INTEGER PRIMARY KEY AUTOINCREMENT,
            userId INTEGER NOT NULL,
            amount REAL NOT NULL,
            purpose TEXT NOT NULL,
            date TEXT NOT NULL,
            time TEXT NOT NULL,
            FOREIGN KEY (userId) REFERENCES userAccount(userId)
        )
    """)

    conn.commit()
    print("Tables Created Successfully!")


if __name__ == "__main__":
    createTables()