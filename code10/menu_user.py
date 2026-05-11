from ticket import get_tickets_by_user
from menu_ticket import show_ticket, create_ticket, add_comment

def my_tickets(user_id):
    tickets = get_tickets_by_user(user_id)
    if not tickets:
        print("\nУ вас нет заявок")
        return
    
    print("\n" + "="*40)
    print("МОИ ЗАЯВКИ")
    print("="*40)
    for t in tickets:
        print(f"#{t.id} | {t.title[:30]} | {t.status}")
    
    tid = input("\nID заявки (0 - назад): ")
    if tid.isdigit() and int(tid) > 0:
        manage_ticket(int(tid), user_id)

def manage_ticket(ticket_id, user_id):
    t = show_ticket(ticket_id)
    if not t:
        return
    
    while True:
        print("\nДЕЙСТВИЯ:")
        print("1. Добавить комментарий")
        if t.status == 'on_review' and t.user_id == user_id:
            print("2. Подтвердить закрытие")
        print("0. Назад")
        
        choice = input("Выберите: ")
        
        if choice == '1':
            add_comment(ticket_id, user_id, 'user')
            t = show_ticket(ticket_id)
        elif choice == '2' and t.status == 'on_review' and t.user_id == user_id:
            t.set_status('closed')
            print("Заявка закрыта!")
            add_comment(ticket_id, user_id, 'user')
            break
        elif choice == '0':
            break
        else:
            print("Неверный выбор")

def user_menu(user):
    while True:
        print("\n" + "="*40)
        print(f"МЕНЮ ПОЛЬЗОВАТЕЛЯ - {user.name}")
        print("="*40)
        print("1. Создать заявку")
        print("2. Мои заявки")
        print("0. Выход")
        print("-"*40)
        
        choice = input("Выберите: ")
        
        if choice == '1':
            create_ticket(user.id)
        elif choice == '2':
            my_tickets(user.id)
        elif choice == '0':
            break
        else:
            print("Неверный выбор")