import sqlite3 as sql

DB_NAME = "weather.db"

def get_db():
    """Get a database connection."""
    conn = sql.connect(DB_NAME)
    return conn

def init_db():
    """Initialize the database."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            name TEXT NOT NULL
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS city (
            email TEXT NOT NULL,
            city TEXT NOT NULL,
            PRIMARY KEY (email, city),
            FOREIGN KEY (email) REFERENCES user (email)
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()

def query_db(query, args=(), one=False):
    """Query the database and return the results."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(query, args)
    results = cursor.fetchall()
    conn.commit()
    cursor.close()
    conn.close()
    return (results[0] if results else None) if one else results

if __name__ == '__main__':
    init_db()
