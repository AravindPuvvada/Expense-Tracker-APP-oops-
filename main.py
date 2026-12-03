from account import Account
from dashboard import menuForm
from database import conn

def main():
    try:
        user=Account(conn)
        menu=menuForm(user)
        result=menu.loginMenu()
        if result:
            menu.showMenu()
        else:
            raise Exception("Login Failed")
    except ValueError as e:
        print("Input Error:",e)
    except Exception as e:
        print(e)

main()
