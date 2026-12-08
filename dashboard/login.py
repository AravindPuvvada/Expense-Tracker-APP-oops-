from dashboard.validators import Validators
class loginMenu:
    def __init__(self,account):
        self.account=account
        self.validation=Validators()

    #------------------------------------------Login Menu---------------------------------
    def loginMenu(self):
        while True:
            print("Login 1")
            print("Register 2")
            print("Exit 3")
            try:
                action=int(input("Enter Your Choice:"))
            except Exception:
                print("Enter only Numerical Values")
                continue
            match action:
                case 1:
                    return self.login()
                case 2:
                    isRegister=self.register()
                    if isRegister:
                        return self.login()
                    return None
                case 3:
                    return None
                case _:
                    print("Enter Your choice in range(1-3)")
                    continue
                
#------------------------------------Login Related Operations------------------------------------------

    #----------------------------------------Registering Account-------------------------------
    def register(self):
        try:
            userName=input("Enter Name:")
            password=input("Enter Password:")
            if not userName or not password:
                raise ValueError("Field cannot be empty")
            while True:
                isValidUserName=self.validation.validUserName(userName)
                if isValidUserName:
                    break 
                userName=input("Enter Name:")
            while True:
                    isValidPassword=self.validation.strongPassword(password)
                    if isValidPassword:
                        break
                    print("It is a Weak Passoword Try Again!!")
                    password=input("Enter Password:")
            self.account.createAccount(userName,password)
            return True

        except ValueError as e:
            print(e)
            return False

    #-----------------------------------------Login Account-------------------------------------
    def login(self):
        try:
            username=input("Enter Your Username:")
            password=input("Enter Your Password:")
            if not username or not password:
                raise ValueError("Fields cannot be Empty")
            userId=self.account.loginAccount(username,password)
            if userId:
                print(f"\nWelcome {username} To the Expense Tracker App")
                return 1
            else:
                print("Enter Valid Login Credentials")
                return 0
        except ValueError as e:
            print(e)

    