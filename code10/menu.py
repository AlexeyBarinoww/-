from menu_auth import auth_menu
from menu_user import user_menu
from menu_operator import operator_menu
from menu_admin import admin_menu

def route_user(user):
    if user is None:
        return False
    
    if user.role == 'user':
        user_menu(user)
    elif user.role == 'operator':
        operator_menu(user)
    elif user.role == 'admin':
        admin_menu(user)
    else:
        print(f"Неизвестная роль: {user.role}")
    
    return True

def main_menu():
    while True:
        user = auth_menu()
        if user is None:
            break
        route_user(user)