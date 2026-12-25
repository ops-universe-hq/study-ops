class Bank:
    def __init__(self, balance):
        self.b = [0] + balance

    def transfer(self, account1, account2, money):
        if not 0 < account2 < len(self.b):
            return False
        if not self.withdraw(account1, money):
            return False
        self.b[account2] += money
        return True

    def deposit(self, account, money):
        if not 0 < account < len(self.b):
            return False
        self.b[account] += money
        return True

    def withdraw(self, account, money):
        if not 0 < account < len(self.b) or self.b[account] < money:
            return False
        self.b[account] -= money
        return True
