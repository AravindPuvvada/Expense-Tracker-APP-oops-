from datetime import datetime
from expenses import Expenses

class menuForm:

    def __init__(self, account):
        self.account = account

    #--------------------------------Adding Expense------------------------------------------
    def addExpense(self):
        try:
            amount = int(input("Enter Your Spended Amount: "))
            purpose = input("Enter Your Purpose: ")
            now = datetime.now()
            date = input("Enter date (DD-MM-YYYY):")
            time = input("Enter time(HH:MM:SS):")
            if date:
                datetime.strptime(date,"%d-%m-%Y")
            else:
                date = now.strftime("%d-%m-%Y")
            if time:
                datetime.strptime(time,"%H:%M:%S")
            else:
                time = now.strftime("%H:%M:%S")
            expense = Expenses(date, time, amount, purpose)
            self.account.addExpense(expense)

        except ValueError:
            print("Invalid input! Enter the amount correctly.")

    #--------------------------------Update Expense-----------------------------------------
    def updateExpense(self):
        self.account.displayExpenses()
        try:
            id=int(input("Enter a Expense Id to Update:"))
            amount=(input("Enter the amount:"))
            purpose=input("Enter the purpose:")
            date = input("Enter date (DD-MM-YYYY): ")
            time = input("Enter time (HH:MM:SS): ")
            if amount:
                amount=int(amount)
            if date:
                datetime.strptime(date,"%d-%m-%Y")
            if time:
                datetime.strptime(time,"%H:%M:%S")
            self.account.updateExpense(id,date,time,amount,purpose)
        except ValueError:
            print("Enter the field Correctly")
            return
    #----------------------------------------Delete Expense------------------------------------
    def deleteExpense(self):
        self.account.displayExpenses()
        try:
            id=int(input("Enter a Expense Id to delete:"))
            self.account.deleteExpense(id)
        
        except ValueError:
            print("Enter only Integer value")

    #----------------------------------------Registering Account-------------------------------
    def register(self):
        try:
            name=input("Enter Name:")
            password=input("Enter Password:")
            if not name or not password:
                raise ValueError("Field cannot be empty")
            
            while True:
                    isValid=self.strongPassword(password)
                    if isValid:
                        break
                    print("It is a Weak Passoword Try Again!!")
                    password=input("Enter Password:")

            self.account.createAccount(name,password)
            
        except ValueError as e:
            print(e)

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


    #----------------------------------------MENU FORMS----------------------------------------
    def loginMenu(self):
        print("Login 1")
        print("Register 2")
        try:
            action=int(input("Enter Your Choice:"))
        except Exception:
            print("Enter only Numerical Values")
        match action:
            case 1:
                return self.login()
            case 2:
                self.register()
                return self.login()

    def showMenu(self):
        while True:
            print("\nAccount Menu 1")
            print("Expense Menu 2")
            print("Exit 3")
            try:
                action=int(input("Enter Your Choice:"))
                match action:
                    case 1:
                        self.accountMenu()
                    case 2:
                        self.ExpenseMenu()
                    case 3:
                        return 
                    case _:
                        print("Enter valid (1-3) only")
                        continue
            except ValueError:
                print("Enter only numerical values in range(1-3)")
                continue

    def accountMenu(self):
        print("\nChange Username 1")
        print("Change Password 2")
        print("Exit 3")
        try:
            action=int(input("Enter Your Choice:"))
            match action:
                case 1:
                    try:
                        userName=input("Enter Your New UserName:")
                        if not userName:
                            raise ValueError("UserName Not be empty")
                        self.account.changeUserName(userName)
                    except ValueError as e:
                        print(e)
                case 2:
                    oldPassword=input("Enter Your old Password:")
                    newPassword=input("Enter Your new Password:")
                    try:
                        if not oldPassword or not newPassword:
                            raise ValueError("Passwords Cannot be empty")
                        while True:
                            isValid=self.strongPassword(newPassword)
                            if isValid:
                                break 
                            newPassword=input("Enter Your new Password:")

                        self.account.changePassword(oldPassword,newPassword)
                    except ValueError as e:
                        print(e)
                case 3:
                    return
                case _:
                    print("Enter only range(1-2)")
        except Exception:
            print("Enter only Numerical Values")

    #--------------------------------------Password Validations---------------------------------------------
    def strongPassword(self,password):
        length=0
        isLowerCase=0
        isUpperCase=0
        isDigit=0
        isSpecial=0
        for i in password:
            if ord(i)>=48 and ord(i)<=57:
                isDigit=1 
            elif ord(i)>=65 and ord(i)<=90:
                isUpperCase=1 
            elif ord(i)>=97 and ord(i)<=122:
                isLowerCase=1 
            elif i == " ":
                length-=1
            else:
                isSpecial=1 
            length+=1
        if isLowerCase and isUpperCase and isDigit and isSpecial and length>=8:
            return True 
        return False



    def ExpenseMenu(self):
        while True:
            print("\nAdd Expense 1")
            print("Display Expenses 2")
            print("Update Expense 3")
            print("Delete Expense 4")
            print("Exit 5")
            try:
                action = int(input("Enter Your Choice: "))

            except ValueError:
                print("Give only numerical values in range (1-5).")
                continue

            match action:
                case 1:
                    self.addExpense()

                case 2:
                    self.account.displayExpenses()

                case 3:
                    self.updateExpense()

                case 4:
                    self.deleteExpense()

                case 5:
                    return

                case _:
                    print("Invalid choice! Select between 1 and 5.")