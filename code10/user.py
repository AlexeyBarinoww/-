from database import get_connection

class User:
    def __init__(self, id=None, login=None, password=None, name=None, role='user'):
        self.id = id
        self.login = login
        self.password = password
        self.name = name
        self.role = role
    
    def save(self):
        conn = get_connection()
        cursor = conn.cursor()
        
        if self.id is None:
            cursor.execute('''
                INSERT INTO users (login, password, name, role)
                VALUES (?, ?, ?, ?)
            ''', (self.login, self.password, self.name, self.role))
            self.id = cursor.lastrowid
        else:
            cursor.execute('''
                UPDATE users SET login=?, password=?, name=?, role=?
                WHERE id=?
            ''', (self.login, self.password, self.name, self.role, self.id))
        
        conn.commit()
        conn.close()
    
    def delete(self):
        if self.id:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM users WHERE id=?", (self.id,))
            conn.commit()
            conn.close()
    
    def make_operator(self):
        self.role = 'operator'
        self.save()
    
    def make_user(self):
        self.role = 'user'
        self.save()

def login_user(login, password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, login, password, name, role FROM users WHERE login=? AND password=?", (login, password))
    row = cursor.fetchone()
    conn.close()
    if row:
        return User(id=row[0], login=row[1], password=row[2], name=row[3], role=row[4])
    return None

def get_user_by_id(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, login, password, name, role FROM users WHERE id=?", (user_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return User(id=row[0], login=row[1], password=row[2], name=row[3], role=row[4])
    return None

def user_exists(login):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM users WHERE login=?", (login,))
    row = cursor.fetchone()
    conn.close()
    return row is not None

def get_all_users():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, login, password, name, role FROM users")
    rows = cursor.fetchall()
    conn.close()
    return [User(id=r[0], login=r[1], password=r[2], name=r[3], role=r[4]) for r in rows]

def get_operators():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, login, password, name, role FROM users WHERE role='operator'")
    rows = cursor.fetchall()
    conn.close()
    return [User(id=r[0], login=r[1], password=r[2], name=r[3], role=r[4]) for r in rows]

def get_normal_users():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, login, password, name, role FROM users WHERE role='user'")
    rows = cursor.fetchall()
    conn.close()
    return [User(id=r[0], login=r[1], password=r[2], name=r[3], role=r[4]) for r in rows]