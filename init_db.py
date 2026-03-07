import sqlite3

def init_db():
    conn = sqlite3.connect("smartcart.db")
    cursor = conn.cursor()

    # Enable Foreign Keys
    cursor.execute("PRAGMA foreign_keys = ON;")

    # Read schema.sql file
    with open("schema.sql", "r") as f:
        schema = f.read()

    cursor.executescript(schema)

    conn.commit()
    conn.close()

    print("Database initialized successfully!")

if __name__ == "__main__":
    init_db()