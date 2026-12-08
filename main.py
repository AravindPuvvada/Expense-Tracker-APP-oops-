from account import Account
from dashboard.login import loginMenu
from dashboard.main_menu import Mainmenu
from database import conn

def main():
    try:
        user=Account(conn)
        menu=Mainmenu(user)
        login=loginMenu(user)
        result=login.loginMenu()
        if result:
            menu.showMenu()
        else:
            raise Exception("Login Failed")
    except ValueError as e:
        print("Input Error:",e)
    except Exception as e:
        print(e)

main()
