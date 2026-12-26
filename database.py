import sqlite3

DATABASE = "campus.db"


def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            category TEXT NOT NULL,
            location TEXT NOT NULL,
            date TEXT NOT NULL,
            contact TEXT NOT NULL,
            status TEXT NOT NULL,
            resolved INTEGER DEFAULT 0
        )
    """)

    conn.commit()
    conn.close()


def add_item(title, description, category, location,
             date, contact, status):

    conn = get_connection()

    conn.execute("""
        INSERT INTO items
        (title, description, category, location,
         date, contact, status)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (title, description, category, location,
          date, contact, status))

    conn.commit()
    conn.close()


def get_all_items():
    conn = get_connection()

    items = conn.execute(
        "SELECT * FROM items ORDER BY id DESC"
    ).fetchall()

    conn.close()
    return items


def search_items(keyword):
    conn = get_connection()

    items = conn.execute("""
        SELECT * FROM items
        WHERE title LIKE ?
        OR category LIKE ?
        OR location LIKE ?
        ORDER BY id DESC
    """, (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%")).fetchall()

    conn.close()
    return items

def mark_resolved(item_id):

    conn = get_connection()

    conn.execute(
        "UPDATE items SET resolved = 1 WHERE id = ?",
        (item_id,)
    )

    conn.commit()
    conn.close()
