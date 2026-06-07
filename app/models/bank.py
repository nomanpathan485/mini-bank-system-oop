from app.models.customer import customer

class Bank:

    def __init__(self):
        self.customers = []

    def add_customer(self, customer):
        self.customers.append(customer)

    def get_customer(self, name):
        for customer in self.customers:
            if customer.name == name:
                return customer

        return None
    def transfer(self, sender_name, receiver_name, amount):

        sender = self.get_customer(sender_name)
        receiver = self.get_customer(receiver_name)

        if not sender or not receiver:
            return "Customer not found"

        if amount > sender.account.get_balance():
            return "Insufficient balance"

        sender.account.withdraw(amount)
        receiver.account.deposit(amount)

        return "Transfer successful"

    def deposit(self, customer_name, amount):
        customer = self.get_customer(customer_name)

        if customer:
            customer.account.deposit(amount)

    def withdraw(self, customer_name, amount):
        customer = self.get_customer(customer_name)

        if customer:
            customer.account.withdraw(amount)

    def show_customer(self, customer_name):
        customer = self.get_customer(customer_name)

        if customer:
            return customer.show_details()