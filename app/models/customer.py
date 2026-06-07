from app.models.bank_account import BankAccount

class customer:
    def __init__(self, name, initial_balance=0):
        self.name = name
        self.account = BankAccount(name,initial_balance)

    def show_details(self):
        return{
            "name": self.name,
            "balance": self.account.get_balance()
        }