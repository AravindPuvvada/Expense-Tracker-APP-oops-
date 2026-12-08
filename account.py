import sqlite3
from argon2 import PasswordHasher #it provides the argon2-cffi library
from argon2.exceptions import VerifyMismatchError
class Account:
    #-------------------Constructor-------------------------------------------
    def __init__(self,conn):
        self.username=None
        self.password=None #Library to install pip install argon2-cffi
        self.conn=conn #DataBase Connection
        self.cursor=conn.cursor() 
        self.userId=None
        self.passwordHasher = PasswordHasher() #it has two methods hash and verify

    #-----------------Creating User Account---------------------------------------
    def createAccount(self,username,password):
        hassedPassword=self.passwordHasher.hash(password) #.hash is to provide a hash to this function
        self.cursor.execute(
            "INSERT INTO userAccount(username,password) VALUES (?,?)",
            (username,hassedPassword)

        )
        self.conn.commit()
        self.username=username
        self.password=password
        print("Account Created Successfully!")

    #---------------------------Login Account----------------------------------------
    def loginAccount(self,username,password):
        self.cursor.execute(
            "SELECT userId,password FROM userAccount WHERE username=?", #selecting userid and hassed password using username
            (username,)
        )
        result=self.cursor.fetchone()
        if result:
            self.userId=result[0]
            hassedPassword=result[1]
            isValid=self.passwordValid(hassedPassword,password)
            if isValid:
                print("Login Successfull")
                return result[0]
            else:
                return 
        print("Username Not Found") #There is No result found 
        return None

    def passwordValid(self,hassedPassword,plainPassword):
        try:
            isValid=self.passwordHasher.verify(hassedPassword,plainPassword) #verify is used to check is that correct password comparing it to hashed password
        except VerifyMismatchError:
            print("Incorrect Password")
            return False 
        return True

    def changePassword(self,oldPassword,newPassword):
        self.cursor.execute(
            "SELECT password FROM userAccount WHERE userId=?",
            (self.userId,)
        )
        result=self.cursor.fetchone()
        hassedPassword=result[0]
        isValid=self.passwordValid(hassedPassword,oldPassword)
        if isValid == False:
            print("You entered the Wrong Password")
            return  
        newHassedPassword=self.passwordHasher.hash(newPassword)
        self.cursor.execute(
            "UPDATE userAccount SET password=? WHERE userId=?",
            (newHassedPassword,self.userId)
        )
        self.conn.commit()
        print("Password Changed Successfully!!")

    def changeUserName(self,userName):
        try:
            self.cursor.execute(
                "UPDATE userAccount SET username=? WHERE userId=?",
                (userName,self.userId)
            )
            self.conn.commit()
            print("Username Updated Successfully!!")
        except sqlite3.IntegrityError:
            self.conn.rollback()
            print("Username Already exists! Try Again with different Username")



    #--------------------Adding Expenses---------------------------------
    def addExpense(self,Expense):
        self.cursor.execute(
            "INSERT INTO Expenses(userId,amount,purpose,date,time) VALUES(?,?,?,?,?)",
            (self.userId,Expense.amount,Expense.purpose,Expense.date,Expense.time)
        )
        self.conn.commit()
        print("Expense Added Successfully!")

    #--------------------Displaying All Expenses----------------------------------------  
    def displayExpenses(self):
        self.cursor.execute(
            "SELECT expenseId,userId,amount,purpose,date,time FROM Expenses WHERE userId=?",
            (self.userId,)
        )
        expenses=self.cursor.fetchall()
        if not expenses:
            print("No expenses found!")
            return
        for expense in expenses:
            print(expense)
              
    
        

    #------------------------Delete a Expense-----------------------------------------
    def deleteExpense(self,id):
        self.cursor.execute(
            "DELETE FROM Expenses WHERE expenseId=? and userId=?",
            (id,self.userId)
        )
        self.conn.commit()
        if self.cursor.rowcount == 0:
            print("Enter a valid Expense Id")
            return
        print("Expense Deleted Successfully")

    #----------------------Update Expense----------------------------------------------
    def updateExpense(self,id,date,time,amount,purpose):
        self.cursor.execute(
        "SELECT expenseId FROM Expenses WHERE expenseId=? AND userId=?",
        (id, self.userId)
    )
        if not self.cursor.fetchone():
            print("Enter valid Expense ID")
            return

        if amount:
            self.cursor.execute(
                "UPDATE Expenses SET amount=? WHERE userId=? and expenseId=?",
                (amount,self.userId,id)
            )
            self.conn.commit()

        if purpose:
            self.cursor.execute(
                "UPDATE Expenses SET purpose=? WHERE userId=? and expenseId=?",
                (purpose,self.userId,id)
            )
            self.conn.commit()
        if date:
            self.cursor.execute(
                "UPDATE Expenses SET date=? WHERE userId=? and expenseId=?",
                (date,self.userId,id)
            )
            self.conn.commit()
        if time:
            self.cursor.execute(
                "UPDATE Expenses SET time=? WHERE userId=? and expenseId=?",
                (time,self.userId,id)
            )
            self.conn.commit()
        print("Expense Updated Successfully!")
