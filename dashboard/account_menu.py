from dashboard.validators import Validators
class accountMenu:
    def __init__(self,account):
        self.account=account
        self.validation=Validators()

    #---------------------------------------------Account Menu---------------------------------------
    def accountMenu(self):
        while True:
            print("\nChange Username 1")
            print("Change Password 2")
            print("Exit 3")
            try:
                action=int(input("Enter Your Choice:"))
                match action:
                    case 1:
                        self.changeUserName()
                    case 2:
                        self.changePassword()
                    case 3:
                        return
                    case _:
                        print("Enter only range(1-2)")
            except Exception:
                print("Enter only Numerical Values")

#------------------------------------------Account Related Functions-------------------------------------

    #--------------------------------Changing UserName----------------------------------------------
    def changeUserName(self):
        try:
            userName=input("Enter Your New UserName:")
            if not userName:
                raise ValueError("UserName Not be empty")
            while True:
                isValidUserName=self.validation.validUserName(userName)
                if isValidUserName:
                    break
                userName=input("Enter Your New UserName:")
            self.account.changeUserName(userName)
        except ValueError as e:
            print(e)

    #-------------------------------Changing Password----------------------------------------------
    def changePassword(self):
        try:
            oldPassword=input("Enter Your old Password:")
            newPassword=input("Enter Your new Password:")
            if not oldPassword or not newPassword:
                raise ValueError("Passwords Cannot be empty")
            while True:
                isValid=self.validation.strongPassword(newPassword)
                if isValid:
                    break 
                print("Your password is too weak Try again!")
                newPassword=input("Enter Your new Password:")
        
            self.account.changePassword(oldPassword,newPassword)
        except ValueError as e:
            print(e)
