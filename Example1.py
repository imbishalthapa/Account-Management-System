#Create Account class with 2 attributes - banalne and account number,->
#Create method for debit,credit and printing the balance

class Account:
    def __init__(self,Balance, Account_Number):
        self.Balance = Balance
        self.Account_Number = Account_Number
#Debit Method
    def debit(self, amount):
        self.Balance -= amount
        print("Rs", amount, "was added")
        print("Total balance:", self.get_balance())
#Credit Method
    def credit(self, amount):
        self.Balance += amount
        print("Rs", amount, "was credited")
        print("Total balance:", self.get_balance())
    def get_balance(self):
        return self.Balance
  

acc1 = Account(20000,1235) 
acc1.debit(1000)
acc1.credit(500)
        