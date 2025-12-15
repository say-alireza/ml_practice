class BankAccount:
    def __init__(self,career,balance = 0):
        self.career = career 
        self.balance = balance
    def deposite(self,amount) : 
        self.balance += amount
        return self.balance
    def withdraw(self,amount) :
        if(self.balance >= amount) : 
             self.balance -= amount
        else:
            print("you do not have enought money")
        return self.balance