from ticket import Ticket, get_ticket_by_id
from comment import Comment, get_comments
from user import get_user_by_id
import time

def get_time():
    return time.strftime("%Y-%m-%d %H:%M:%S")

def add_comment(ticket_id, author_id, author_type):
    print("\nДобавление комментария")
    text = input("Текст: ")
    if text.strip():
        com = Comment(text=text, ticket_id=ticket_id, author_id=author_id, author_type=author_type)
        com.save()
        print("Комментарий добавлен")
        return True
    else:
        print("Пустой комментарий")
        return False

def show_ticket(ticket_id):
    t = get_ticket_by_id(ticket_id)
    if not t:
        print("Заявка не найдена")
        return None
    
    status_name = {'new': 'Новая', 'in_work': 'В работе', 'on_review': 'На проверке', 'closed': 'Закрыта'}
    priority_name = {'low': 'Низкий', 'medium': 'Средний', 'high': 'Высокий', 'critical': 'Критический'}
    
    user = get_user_by_id(t.user_id)
    operator = get_user_by_id(t.operator_id) if t.operator_id else None
    
    print("\n" + "="*50)
    print(f"Заявка #{t.id}")
    print("="*50)
    print(f"Тема: {t.title}")
    print(f"Описание: {t.description}")
    print(f"Приоритет: {priority_name.get(t.priority, t.priority)}")
    print(f"Статус: {status_name.get(t.status, t.status)}")
    print(f"Автор: {user.name if user else '?'}")
    if operator:
        print(f"Оператор: {operator.name}")
    print(f"Создана: {t.created_date}")
    if t.closed_date:
        print(f"Закрыта: {t.closed_date}")
    
    comments = get_comments(ticket_id)
    if comments:
        print("\nКомментарии:")
        for c in comments:
            author = get_user_by_id(c.author_id)
            author_name = author.name if author else '?'
            print(f"  [{c.created_date}] {author_name}: {c.text}")
    else:
        print("\nНет комментариев")
    print("="*50)
    return t

def create_ticket(user_id):
    print("\n" + "="*40)
    print("НОВАЯ ЗАЯВКА")
    print("="*40)
    
    title = input("Тема: ")
    if not title:
        print("Тема обязательна")
        return None
    
    desc = input("Описание: ")
    
    print("\nПриоритет:")
    print("1. Низкий")
    print("2. Средний")
    print("3. Высокий")
    print("4. Критический")
    p = input("Выберите (1-4, Enter - средний): ")
    
    if p == '1':
        priority = 'low'
    elif p == '2':
        priority = 'medium'
    elif p == '3':
        priority = 'high'
    elif p == '4':
        priority = 'critical'
    else:
        priority = 'medium'
    
    t = Ticket(title=title, description=desc, priority=priority, user_id=user_id)
    t.save()
    
    print(f"Заявка #{t.id} создана!")
    
    ans = input("Добавить комментарий? (да/нет): ")
    if ans.lower() == 'да':
        add_comment(t.id, user_id, 'user')
    
    return t