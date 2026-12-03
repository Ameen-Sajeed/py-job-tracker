import sqlite3

def get_connection():
    connection = sqlite3.connect("jobs.db")
    connection.row_factory = sqlite3.Row
    return connection


def create_table():

    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            position TEXT NOT NULL,
            location TEXT NOT NULL,
            salary REAL NOT NULL,
            status TEXT DEFAULT 'applied'
        )
    """)

    connection.commit()
    connection.close()