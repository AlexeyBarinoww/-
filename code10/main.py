from database import init_db, add_test_admin
from menu import main_menu

def main():
    init_db()
    add_test_admin()
    
#адм admin / admin
#пользов pol/pol
#оператор op/op
    
    main_menu()

if __name__ == "__main__":
    main()