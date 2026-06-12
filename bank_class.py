class BankSystem:
    def __init__(self, account_name):
        self.owner = account_name
        self.balance = 0.0

    def deposit(self, money):
        self.balance += money
        return self.balance

    def withdraw(self, money):
        self.balance -= money
        return self.balance

    def show_remain(self):
        return self.balance
