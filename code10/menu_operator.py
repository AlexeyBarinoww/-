from ticket import get_tickets_by_operator, get_free_tickets, get_ticket_by_id, get_all_tickets
from menu_ticket import show_ticket, add_comment
from comment import Comment
from user import get_user_by_id

def my_tickets(operator_id):
    tickets = get_tickets_by_operator(operator_id)
    if not tickets:
        print("\nНет назначенных заявок")
        return
    
    print("\n" + "="*40)
    print("МОИ ЗАЯВКИ")
    print("="*40)
    for t in tickets:
        print(f"#{t.id} | {t.title[:30]} | {t.status}")
    
    tid = input("\nID заявки (0 - назад): ")
    if tid.isdigit() and int(tid) > 0:
        manage_ticket(int(tid), operator_id)

def manage_ticket(ticket_id, operator_id):
    t = show_ticket(ticket_id)
    if not t:
        return
    
    while True:
        print("\nДЕЙСТВИЯ ОПЕРАТОРА:")
        print("1. Добавить комментарий")
        print("2. Изменить статус")
        print("3. Изменить приоритет")
        print("0. Назад")
        
        choice = input("Выберите: ")
        
        if choice == '1':
            add_comment(ticket_id, operator_id, 'operator')
            t = show_ticket(ticket_id)
        
        elif choice == '2':
            print("\nСТАТУСЫ:")
            print("1. В работе")
            print("2. На проверке")
            print("3. Закрыть")
            s = input("Выберите (1-3): ")
            if s == '1':
                t.set_status('in_work')
                print("Статус: В работе")
                add_comment(ticket_id, operator_id, 'operator')
            elif s == '2':
                t.set_status('on_review')
                print("Статус: На проверке")
                add_comment(ticket_id, operator_id, 'operator')
            elif s == '3':
                t.set_status('closed')
                print("Заявка закрыта")
                add_comment(ticket_id, operator_id, 'operator')
                break
            t = show_ticket(ticket_id)
        
        elif choice == '3':
            print("\nПРИОРИТЕТЫ:")
            print("1. Низкий")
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
        
        elif choice == '0':
            break
        else:
            print("Неверный выбор")

def free_tickets(operator_id):
    tickets = get_free_tickets()
    if not tickets:
        print("\nНет свободных заявок")
        return
    
    print("\n" + "="*40)
    print("СВОБОДНЫЕ ЗАЯВКИ")
    print("="*40)
    for t in tickets:
        user = get_user_by_id(t.user_id)
        user_name = user.name if user else '?'
        print(f"#{t.id} | {t.title[:30]} | {t.priority} | Автор: {user_name}")
    
    tid = input("\nID заявки (0 - назад): ")
    if tid.isdigit() and int(tid) > 0:
        t = get_ticket_by_id(int(tid))
        if t and t.operator_id is None:
            t.assign(operator_id)
            print(f"Заявка #{t.id} назначена на вас")
            com = Comment(text="Взял заявку в работу", ticket_id=t.id, 
                         author_id=operator_id, author_type='operator')
            com.save()
            manage_ticket(t.id, operator_id)
        else:
            print("Заявка не найдена")

def total_tickets(operator_id):
    # показывает всего заявок в системе (для статистики)
    tickets = get_all_tickets()
    if not tickets:
        print("\nНет заявок")
        return
    
    status_name = {'new': 'Новая', 'in_work': 'В работе', 'on_review': 'На проверке', 'closed': 'Закрыта'}
    
    print("\n" + "="*40)
    print("ВСЕГО ЗАЯВОК В СИСТЕМЕ")
    print("="*40)
    
    new_count = 0
    work_count = 0
    review_count = 0
    closed_count = 0
    
    for t in tickets:
        if t.status == 'new':
            new_count += 1
        elif t.status == 'in_work':
            work_count += 1
        elif t.status == 'on_review':
            review_count += 1
        elif t.status == 'closed':
            closed_count += 1
    
    print(f"Всего заявок: {len(tickets)}")
    print(f"  - Новые: {new_count}")
    print(f"  - В работе: {work_count}")
    print(f"  - На проверке: {review_count}")
    print(f"  - Закрытые: {closed_count}")
    
    input("\nНажмите Enter для продолжения...")

def operator_menu(user):
    while True:
        print("\n" + "="*40)
        print(f"МЕНЮ ОПЕРАТОРА - {user.name}")
        print("="*40)
        print("1. Свободные заявки")
        print("2. Мои заявки")
        print("3. Сколько всего заявок")
        print("0. Выход")
        print("-"*40)
        
        choice = input("Выберите: ")
        
        if choice == '1':
            free_tickets(user.id)
        elif choice == '2':
            my_tickets(user.id)
        elif choice == '3':
            total_tickets(user.id)
        elif choice == '0':
            break
        else:
            print("Неверный выбор")