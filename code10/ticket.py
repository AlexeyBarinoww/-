from database import get_connection
import time

def get_time():
    return time.strftime("%Y-%m-%d %H:%M:%S")

class Ticket:
    def __init__(self, id=None, title=None, description=None, priority='medium',
                 status='new', user_id=None, operator_id=None, created_date=None, closed_date=None):
        self.id = id
        self.title = title
        self.description = description
        self.priority = priority
        self.status = status
        self.user_id = user_id
        self.operator_id = operator_id
        self.created_date = created_date if created_date else get_time()
        self.closed_date = closed_date
    
    def save(self):
        conn = get_connection()
        cursor = conn.cursor()
        
        if self.id is None:
            cursor.execute('''
                INSERT INTO tickets (title, description, priority, status, user_id, operator_id, created_date, closed_date)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (self.title, self.description, self.priority, self.status, 
                  self.user_id, self.operator_id, self.created_date, self.closed_date))
            self.id = cursor.lastrowid
        else:
            cursor.execute('''
                UPDATE tickets 
                SET title=?, description=?, priority=?, status=?, user_id=?, operator_id=?, closed_date=?
                WHERE id=?
            ''', (self.title, self.description, self.priority, self.status,
                  self.user_id, self.operator_id, self.closed_date, self.id))
        
        conn.commit()
        conn.close()
    
    def set_status(self, new_status):
        self.status = new_status
        if new_status == 'closed':
            self.closed_date = get_time()
        self.save()
    
    def assign(self, operator_id):
        self.operator_id = operator_id
        self.status = 'in_work'
        self.save()

def get_all_tickets():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, description, priority, status, user_id, operator_id, created_date, closed_date FROM tickets")
    rows = cursor.fetchall()
    conn.close()
    return [Ticket(id=r[0], title=r[1], description=r[2], priority=r[3],
                   status=r[4], user_id=r[5], operator_id=r[6],
                   created_date=r[7], closed_date=r[8]) for r in rows]

def get_ticket_by_id(ticket_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, description, priority, status, user_id, operator_id, created_date, closed_date FROM tickets WHERE id=?", (ticket_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return Ticket(id=row[0], title=row[1], description=row[2], priority=row[3],
                      status=row[4], user_id=row[5], operator_id=row[6],
                      created_date=row[7], closed_date=row[8])
    return None

def get_tickets_by_user(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, description, priority, status, user_id, operator_id, created_date, closed_date FROM tickets WHERE user_id=?", (user_id,))
    rows = cursor.fetchall()
    conn.close()
    return [Ticket(id=r[0], title=r[1], description=r[2], priority=r[3],
                   status=r[4], user_id=r[5], operator_id=r[6],
                   created_date=r[7], closed_date=r[8]) for r in rows]

def get_tickets_by_operator(operator_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, description, priority, status, user_id, operator_id, created_date, closed_date FROM tickets WHERE operator_id=?", (operator_id,))
    rows = cursor.fetchall()
    conn.close()
    return [Ticket(id=r[0], title=r[1], description=r[2], priority=r[3],
                   status=r[4], user_id=r[5], operator_id=r[6],
                   created_date=r[7], closed_date=r[8]) for r in rows]

def get_free_tickets():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, description, priority, status, user_id, operator_id, created_date, closed_date FROM tickets WHERE operator_id IS NULL AND status='new'")
    rows = cursor.fetchall()
    conn.close()
    return [Ticket(id=r[0], title=r[1], description=r[2], priority=r[3],
                   status=r[4], user_id=r[5], operator_id=r[6],
                   created_date=r[7], closed_date=r[8]) for r in rows]