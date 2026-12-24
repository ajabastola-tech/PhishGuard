import os
import psycopg2


def get_connection():
    return psycopg2.connect(os.environ["DATABASE_URL"])


def create_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reports (
            id SERIAL PRIMARY KEY,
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

    # Blocks Supabase's public API from reading this table directly
    cursor.execute("ALTER TABLE reports ENABLE ROW LEVEL SECURITY")

    connection.commit()
    connection.close()