
import sqlite3
from pathlib import Path

# Find the main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Store the database inside the database folder
DATABASE_PATH = BASE_DIR / "database" / "localfix.db"


def get_connection():
    return sqlite3.connect(DATABASE_PATH)


def create_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            category TEXT NOT NULL,
            province TEXT NOT NULL,
            district TEXT NOT NULL,
            municipality TEXT NOT NULL,
            ward TEXT NOT NULL,
            status TEXT DEFAULT 'Pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_table()
    print("LocalFix database and reports table created successfully!")

