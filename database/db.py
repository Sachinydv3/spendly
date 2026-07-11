import sqlite3

def get_db():
    """Returns a SQLite connection with foreign keys enabled and row factory set to sqlite3.Row."""
    conn = sqlite3.connect('expense_tracker.db')
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys = ON')
    return conn

def init_db():
    """Creates the database tables if they don't exist."""
    conn = get_db()
    cursor = conn.cursor()

    # Create users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    ''')

    # Create categories table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            user_id INTEGER NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
        )
    ''')

    # Create expenses table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL NOT NULL,
            description TEXT,
            date TEXT NOT NULL,
            category_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            FOREIGN KEY (category_id) REFERENCES categories (id) ON DELETE CASCADE,
            FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
        )
    ''')

    conn.commit()
    conn.close()

def seed_db():
    """Inserts sample data for development testing."""
    conn = get_db()
    cursor = conn.cursor()

    # Check if we already have a user to avoid duplicate inserts
    cursor.execute('SELECT COUNT(*) FROM users')
    user_count = cursor.fetchone()[0]

    if user_count == 0:
        # Insert a sample user
        cursor.execute(
            'INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)',
            ('user1', 'user@example.com', 'hashed_password_placeholder')
        )
        user_id = cursor.lastrowid

        # Insert sample categories
        categories = [
            ('Food', user_id),
            ('Transport', user_id),
            ('Entertainment', user_id),
            ('Shopping', user_id),
            ('Utilities', user_id)
        ]
        cursor.executemany(
            'INSERT INTO categories (name, user_id) VALUES (?, ?)',
            categories
        )

        # Insert sample expenses
        from datetime import date, timedelta
        today = date.today()
        expenses = [
            (250.00, 'Groceries', today.isoformat(), 1, user_id),  # Food category id is 1
            (120.00, 'Gas', (today - timedelta(days=1)).isoformat(), 2, user_id),  # Transport
            (500.00, 'Concert tickets', (today - timedelta(days=2)).isoformat(), 3, user_id),  # Entertainment
            (50.00, 'Book', (today - timedelta(days=3)).isoformat(), 1, user_id),  # Food
            (30.00, 'Bus fare', (today - timedelta(days=4)).isoformat(), 2, user_id),  # Transport
        ]
        cursor.executemany(
            'INSERT INTO expenses (amount, description, date, category_id, user_id) VALUES (?, ?, ?, ?, ?)',
            expenses
        )

        conn.commit()

    conn.close()