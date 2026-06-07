class BankAccount:
    def __init__(self, owner, balance =0):
        self.owner = owner
        self._balance = balance

    def deposit(self, amount):
        if amount <= 0:
            return "invalid amount"
        self._balance += amount
        return self._balance

    def withdraw(self,amount):
        if amount > self._balance:
            return "insuffiecient balance"
        self._balance -= amount
        return self._balance
    def get_balance(self):
        return self._balance