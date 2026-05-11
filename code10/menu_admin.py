from user import get_all_users, get_user_by_id, get_operators, get_normal_users
from ticket import get_all_tickets, get_ticket_by_id
from menu_ticket import show_ticket, add_comment
from comment import Comment

def list_users():
    users = get_all_users()
    print("\n" + "="*50)
    print("ВСЕ ПОЛЬЗОВАТЕЛИ")
    print("="*50)
    for u in users:
        role_name = ''
        if u.role == 'admin':
            role_name = 'Админ'
        elif u.role == 'operator':
            role_name = 'Оператор'
        else:
            role_name = 'Пользователь'
        print(f"{u.id} | {u.name} | {u.login} | {role_name}")

def add_operator():
    print("\n" + "="*40)
    print("ДОБАВИТЬ ОПЕРАТОРА")
    print("="*40)
    
    login = input("Логин: ")
    from user import user_exists
    if user_exists(login):
        print("Логин уже есть!")
        return
    
    password = input("Пароль: ")
    name = input("Имя: ")
    
    from user import User
    u = User(login=login, password=password, name=name, role='operator')
    u.save()
    print(f"Оператор {name} добавлен!")

def promote():
    users = get_normal_users()
    if not users:
        print("\nНет обычных пользователей")
        return
    
    print("\n" + "="*40)
    print("ОБЫЧНЫЕ ПОЛЬЗОВАТЕЛИ")
    print("="*40)
    for u in users:
        print(f"{u.id} | {u.name} | {u.login}")
    
    uid = input("\nID пользователя для повышения (0 - назад): ")
    if uid.isdigit() and int(uid) > 0:
        u = get_user_by_id(int(uid))
        if u and u.role == 'user':
            u.make_operator()
            print(f"{u.name} теперь оператор!")
        else:
            print("Не найден или уже оператор")

def demote():
    operators = get_operators()
    if not operators:
        print("\nНет операторов")
        return
    
    print("\n" + "="*40)
    print("ОПЕРАТОРЫ")
    print("="*40)
    for u in operators:
        print(f"{u.id} | {u.name} | {u.login}")
    
    uid = input("\nID оператора для понижения (0 - назад): ")
    if uid.isdigit() and int(uid) > 0:
        u = get_user_by_id(int(uid))
        if u and u.role == 'operator':
            u.make_user()
            print(f"{u.name} теперь обычный пользователь!")
        else:
            print("Не найден или уже не оператор")

def delete_user():
    users = get_all_users()
    print("\n" + "="*40)
    print("УДАЛЕНИЕ ПОЛЬЗОВАТЕЛЯ")
    print("="*40)
    for u in users:
        if u.role != 'admin':
            print(f"{u.id} | {u.name} | {u.role}")
    
    uid = input("\nID пользователя (0 - назад): ")
    if uid.isdigit() and int(uid) > 0:
        u = get_user_by_id(int(uid))
        if u and u.role != 'admin':
            confirm = input(f"Удалить {u.name}? (да/нет): ")
            if confirm.lower() == 'да':
                u.delete()
                print(f"{u.name} удален")
        elif u and u.role == 'admin':
            print("Нельзя удалить админа")
        else:
            print("Не найден")

def all_tickets():
    tickets = get_all_tickets()
    if not tickets:
        print("\nНет заявок")
        return
    
    status_name = {'new': 'Новая', 'in_work': 'В работе', 'on_review': 'На проверке', 'closed': 'Закрыта'}
    
    print("\n" + "="*50)
    print("ВСЕ ЗАЯВКИ")
    print("="*50)
    for t in tickets:
        user = get_user_by_id(t.user_id)
        user_name = user.name if user else '?'
        print(f"#{t.id} | {t.title[:25]} | {status_name.get(t.status, t.status)} | {user_name}")
    
    tid = input("\nID заявки (0 - назад): ")
    if tid.isdigit() and int(tid) > 0:
        admin_manage_ticket(int(tid))

def admin_manage_ticket(ticket_id):
    t = show_ticket(ticket_id)
    if not t:
        return
    
    while True:
        print("\nДЕЙСТВИЯ АДМИНА:")
        print("1. Добавить комментарий")
        print("2. Изменить статус")
        print("3. Изменить приоритет")
        print("4. Назначить оператора")
        print("0. Назад")
        
        choice = input("Выберите: ")
        
        if choice == '1':
            add_comment(ticket_id, 1, 'operator')
            t = show_ticket(ticket_id)
        
        elif choice == '2':
            print("\n1. Новая")
            print("2. В работе")
            print("3. На проверке")
            print("4. Закрыта")
            s = input("Выберите (1-4): ")
            if s == '1':
                t.set_status('new')
            elif s == '2':
                t.set_status('in_work')
            elif s == '3':
                t.set_status('on_review')
            elif s == '4':
                t.set_status('closed')
            print("Статус изменен")
            t = show_ticket(ticket_id)
        
        elif choice == '3':
            print("\n1. Низкий")
            print("2. Средний")
            print("3. Высокий")
            print("4. Критический")
            p = input("Выберите (1-4): ")
            if p == '1':
                t.priority = 'low'
            elif p == '2':
                t.priority = 'medium'
            elif p == '3':
                t.priority = 'high'
            elif p == '4':
                t.priority = 'critical'
            t.save()
            print("Приоритет изменен")
            t = show_ticket(ticket_id)
        
        elif choice == '4':
            operators = get_operators()
            if not operators:
                print("\nНет операторов!")
                continue
            print("\nОПЕРАТОРЫ:")
            for o in operators:
                print(f"{o.id} | {o.name}")
            oid = input("ID оператора: ")
            if oid.isdigit():
                t.assign(int(oid))
                print("Оператор назначен")
                com = Comment(text="Админ назначил оператора", ticket_id=ticket_id,
                             author_id=1, author_type='operator')
                com.save()
                t = show_ticket(ticket_id)
        
        elif choice == '0':
            break
        else:
            print("Неверный выбор")

def admin_menu(user):
    while True:
        print("\n" + "="*50)
        print(f"МЕНЮ крутого АДМИНА")
        print("="*50)
        print("1. Все пользователи")
        print("2. Добавить оператора")
        print("3. Повысить до оператора")
        print("4. Понизить до пользователя")
        print("5. Удалить пользователя")
        print("6. Все заявки")
        print("0. Выход")
        print("-"*40)
        
        choice = input("Выберите: ")
        
        if choice == '1':
            list_users()
        elif choice == '2':
            add_operator()
        elif choice == '3':
            promote()
        elif choice == '4':
            demote()
        elif choice == '5':
            delete_user()
        elif choice == '6':
            all_tickets()
        elif choice == '0':
            break
        else:
            print("Неверный выбор")