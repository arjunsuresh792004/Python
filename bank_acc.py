class Bank:

    def __init__(self, accno, name, acctype, balance):
        self.accno = accno
        self.name = name
        self.acctype = acctype
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount
        print("Deposited amount:", amount)
        print("Current balance:", self.balance)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
            print("Withdrawn amount:", amount)
            print("Current balance:", self.balance)
        else:
            print("Insufficient balance")

    def display(self):
        print("Account number:", self.accno)
        print("Name:", self.name)
        print("Account type:", self.acctype)
        print("Balance:", self.balance)


accno = int(input("Enter account number: "))
name = input("Enter name: ")
acctype = input("Enter account type: ")
balance = int(input("Enter balance: "))

b1 = Bank(accno, name, acctype, balance)

b1.display()

d = int(input("Enter amount to deposit: "))
b1.deposit(d)

w = int(input("Enter amount to withdraw: "))
b1.withdraw(w)
