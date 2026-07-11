import sqlite3
from werkzeug.security import generate_password_hash
from datetime import date, timedelta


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
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TEXT DEFAULT (datetime('now'))
        )
    ''')

    # Create categories table (for custom categories per user)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            user_id INTEGER NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        )
    ''')

    # Create expenses table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL,  -- YYYY-MM-DD format
            description TEXT,
            created_at TEXT DEFAULT (datetime('now')),
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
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
        password_hash = generate_password_hash('demo123')
        cursor.execute(
            'INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)',
            ('Demo User', 'demo@spendly.com', password_hash)
        )
        user_id = cursor.lastrowid

        # Insert sample expenses with fixed categories
        today = date.today()

        # Create 8 expenses, ensuring at least one per category
        # We'll distribute: first 7 each get one, the 8th goes to 'Other' again
        expenses_data = [
            (250.00, 'Groceries', today.isoformat(), 'Food'),
            (120.00, 'Gas', (today - timedelta(days=1)).isoformat(), 'Transport'),
            (85.50, 'Electricity bill', (today - timedelta(days=2)).isoformat(), 'Bills'),
            (45.00, 'Pharmacy', (today - timedelta(days=3)).isoformat(), 'Health'),
            (500.00, 'Concert tickets', (today - timedelta(days=4)).isoformat(), 'Entertainment'),
            (75.25, 'New shirt', (today - timedelta(days=5)).isoformat(), 'Shopping'),
            (20.00, 'Donation', (today - timedelta(days=6)).isoformat(), 'Other'),
            (33.50, 'Office supplies', (today - timedelta(days=7)).isoformat(), 'Other'),
        ]

        for amount, description, expense_date, category in expenses_data:
            cursor.execute(
                '''INSERT INTO expenses (amount, description, date, category, user_id)
                   VALUES (?, ?, ?, ?, ?)''',
                (amount, description, expense_date, category, user_id)
            )

        conn.commit()

    conn.close()