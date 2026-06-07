from app.models.bank import Bank
from app.models.customer import customer

bank = Bank()

bank.add_customer(customer("Noman", 2000))
bank.add_customer(customer("Amir", 2500))

bank.deposit("Noman", 500)

bank.withdraw("Amir", 1000)

print(bank.show_customer("Noman"))
print(bank.show_customer("Amir"))

bank.transfer("Noman", "Amir", 500)

print(bank.show_customer("Noman"))
print(bank.show_customer("Amir"))