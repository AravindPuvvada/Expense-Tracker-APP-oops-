from datetime import datetime
from expenses import Expenses
class expenseMenu:
    def __init__(self,account):
        self.account=account
    #--------------------------------------------Expense Menu------------------------------------------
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
