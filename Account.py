class BankAccount:
    def __init__(self, account_number, account_holder, balance=0):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f" Deposit successful! NPR {amount} added to your account.")
        else:
            print(" Invalid deposit amount!")
            
    def withdraw(self, amount):
        if amount <= 0:
            print(" Invalid withdrawal amount!")
        elif amount > self.balance:
            print(" Insufficient balance!")
        else:
            self.balance -= amount
            print(f"NPR {amount} withdrawn successfully.")

    def display_balance(self):
        print(f" Account Holder: {self.account_holder}")
        print(f" Account Number: {self.account_number}")
        print(f" Current Balance: NPR {self.balance}\n")

# Creating account objects
account1 = BankAccount("123456", "Bishal Thapa", 10000)

# Display initial balance
account1.display_balance()

# Perform deposit
account1.deposit(5000)
account1.display_balance()

# Perform withdrawal
account1.withdraw(3000)
account1.display_balance()

# Try to withdraw more than balance
account1.withdraw(20000)
account1.display_balance()
