
import sqlite3

def connect_db():
    connection = sqlite3.connect("contacts.db")
    connection.row_factory = sqlite3.Row

    connection.execute("""
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            subject TEXT NOT NULL,
            message TEXT NOT NULL
        )
    """)

    connection.commit()
    return connection


if __name__ == "__main__":
    db = connect_db()
    print("Database connected successfully!")
    print("Contacts table created successfully!")
    db.close()
