from user import User, login_user, user_exists

def register():
    print("\n" + "="*40)
    print("РЕГИСТРАЦИЯ")
    print("="*40)
    
    login = input("Логин: ")
    if user_exists(login):
        print("Ошибка: такой логин уже есть!")
        return None
    
    password = input("Пароль: ")
    pass2 = input("Повторите пароль: ")
    
    if password != pass2:
        print("Ошибка: пароли не совпадают!")
        return None
    
    name = input("Имя: ")
    
    user = User(login=login, password=password, name=name, role='user')
    user.save()
    
    print(f"\nРегистрация успешна!")
    print(f"Добро пожаловать, {name}!")
    print("Ваша роль: пользователь")
    return user

def auth_menu():
    print("\n" + "="*40)
    print("ТЕХПОДДЕРЖКА")
    print("="*40)
    print("1. Вход")
    print("2. Регистрация")
    print("0. Выход")
    print("-"*40)
    
    choice = input("Выберите: ")
    
    if choice == '1':
        login = input("Логин: ")
        password = input("Пароль: ")
        user = login_user(login, password)
        if user:
            print(f"Добро пожаловать, {user.name}")
            return user
        else:
            print("Неверный логин или пароль!")
            return None
    elif choice == '2':
        return register()
    elif choice == '0':
        return None
    else:
        print("Неверный выбор")
        return None