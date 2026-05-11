import sqlite3
DB_NAME = "tech_support.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    
    # таблица пользователей
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            login TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            name TEXT NOT NULL,
            role TEXT DEFAULT 'user'
        )
    ''')
    
    # таблица заявок
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            priority TEXT DEFAULT 'medium',
            status TEXT DEFAULT 'new',
            user_id INTEGER,
            operator_id INTEGER,
            created_date TEXT,
            closed_date TEXT,
            FOREIGN KEY (user_id) REFERENCES users(id),
            FOREIGN KEY (operator_id) REFERENCES users(id)
        )
    ''')
    
    # таблица комментариев
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            ticket_id INTEGER,
            author_id INTEGER,
            author_type TEXT,
            created_date TEXT,
            FOREIGN KEY (ticket_id) REFERENCES tickets(id)
        )
    ''')
    
    conn.commit()
    conn.close()

def add_test_admin():
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM users WHERE role='admin'")
    if cursor.fetchone()[0] == 0:
        cursor.execute('''
            INSERT INTO users (login, password, name, role)
            VALUES (?, ?, ?, ?)
        ''', ('admin', 'admin', 'Админ', 'admin'))
        conn.commit()
    
    conn.close()