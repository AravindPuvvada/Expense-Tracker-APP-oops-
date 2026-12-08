class Validators:
#-------------------------------------------Validations----------------------------------------------------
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

    #-------------------------------------------------------UserName Validations-------------------------------------------------
    def validUserName(self,userName):
        for i in userName:
            if ord(i)>=65 and ord(i)<=90:
                print("Username must be lowerCase only!!")
                return False 
            elif i==" ":
                print("Username must not contains the space!!")
                return False
            elif ord(i)>=97 and  ord(i)<=122:
                pass 
            elif ord(i)>=48 and ord(i) <=57:
                pass
            elif i =="_":
                pass 
            else:
                print("UserName does not contains the Special Characters!!")
                return False 
        if len(userName)>=5:
            return True 
        return False