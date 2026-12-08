from dashboard.account_menu import accountMenu
from dashboard.expense_menu import expenseMenu
class Mainmenu:
    def __init__(self,account):
        self.accountMenu=accountMenu(account)
        self.expenseMenu=expenseMenu(account)

    #--------------------------------Main Menu--------------------------------------
    def showMenu(self):
        while True:
            print("\nAccount Menu 1")
            print("Expense Menu 2")
            print("Exit 3")
            try:
                action=int(input("Enter Your Choice:"))
                match action:
                    case 1:
                        self.accountMenu.accountMenu()
                    case 2:
                        self.expenseMenu.ExpenseMenu()
                    case 3:
                        return 
                    case _:
                        print("Enter valid (1-3) only")
                        continue
            except ValueError:
                print("Enter only numerical values in range(1-3)")
                continue