from database import get_connection
import time

def get_time():
    return time.strftime("%Y-%m-%d %H:%M:%S")

class Comment:
    def __init__(self, id=None, text=None, ticket_id=None, author_id=None, author_type=None, created_date=None):
        self.id = id
        self.text = text
        self.ticket_id = ticket_id
        self.author_id = author_id
        self.author_type = author_type
        self.created_date = created_date if created_date else get_time()
    
    def save(self):
        conn = get_connection()
        cursor = conn.cursor()
        
        if self.id is None:
            cursor.execute('''
                INSERT INTO comments (text, ticket_id, author_id, author_type, created_date)
                VALUES (?, ?, ?, ?, ?)
            ''', (self.text, self.ticket_id, self.author_id, self.author_type, self.created_date))
            self.id = cursor.lastrowid
        else:
            cursor.execute('''
                UPDATE comments SET text=?, ticket_id=?, author_id=?, author_type=?
                WHERE id=?
            ''', (self.text, self.ticket_id, self.author_id, self.author_type, self.id))
        
        conn.commit()
        conn.close()

def get_comments(ticket_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, text, ticket_id, author_id, author_type, created_date FROM comments WHERE ticket_id=?", (ticket_id,))
    rows = cursor.fetchall()
    conn.close()
    return [Comment(id=r[0], text=r[1], ticket_id=r[2], author_id=r[3], author_type=r[4], created_date=r[5]) for r in rows]