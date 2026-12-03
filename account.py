import sqlite3
class Account:
    #-------------------Constructor-------------------------------------------
    def __init__(self,conn):
        self.username=None
        self.password=None 
        self.conn=conn
        self.cursor=conn.cursor()
        self.expenses={}
        self.expenseId=0
        self.userId=None

    #-----------------Creating User Account---------------------------------------
    def createAccount(self,username,password):
        self.cursor.execute(
            "INSERT INTO userAccount(username,password) VALUES (?,?)",
            (username,password)

        )
        self.conn.commit()
        self.username=username
        self.password=password
        print("Account Created Successfully!")

    #---------------------------Login Account----------------------------------------
    def loginAccount(self,username,password):
        self.cursor.execute(
            "SELECT userId FROM userAccount WHERE username=? AND password=?",
            (username,password)
        )
        result=self.cursor.fetchone()
        if result:
            self.userId=result[0]
            print("Login Successfull")
            return result[0]
        return None

    def changePassword(self,oldPassword,newPassword):
        self.cursor.execute(
            "SELECT password FROM userAccount WHERE userId=?",
            (self.userId,)
        )
        result=self.cursor.fetchone()
        if result[0] != oldPassword:
            print("Enter Your Old password Correctly")
            return 
        self.cursor.execute(
            "UPDATE userAccount SET password=? WHERE userId=?",
            (newPassword,self.userId)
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



    #--------------------Adding Expenses In dictonary---------------------------------
    def addExpense(self,Expense):
        self.expenses[self.expenseId]=Expense
        id=self.expenseId
        self.cursor.execute(
            "INSERT INTO Expenses(userId,amount,purpose,date,time) VALUES(?,?,?,?,?)",
            (self.userId,self.expenses[id].amount,self.expenses[id].purpose,self.expenses[id].date,self.expenses[id].time)
        )
        self.conn.commit()
        self.expenseId+=1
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
