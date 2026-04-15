print("\n--- Practical 11: Bank Account System ---")

class BankAccount:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance        = balance

    def deposit(self, amount):
        self.balance = self.balance + amount
        print("Deposited:", amount, "| New Balance:", self.balance)

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds.")
        else:
            self.balance = self.balance - amount
            print("Withdrawn:", amount, "| New Balance:", self.balance)

    def get_balance(self):
        return self.balance


class Customer:
    def __init__(self, name, customer_id):
        self.name        = name
        self.customer_id = customer_id
        self.account     = None

    def set_account(self, account):
        self.account = account

    def show_details(self):
        print("Customer:", self.name, "| ID:", self.customer_id)
        if self.account:
            print("Account No:", self.account.account_number,
                  "| Balance:", self.account.get_balance())


class Bank:
    def __init__(self, bank_name):
        self.bank_name = bank_name
        self.customers = []

    def add_customer(self, customer):
        self.customers.append(customer)
        print("Customer", customer.name, "added to", self.bank_name)

    def show_all_customers(self):
        print("All Customers in", self.bank_name)
        i = 0
        while i < len(self.customers):
            self.customers[i].show_details()
            i = i + 1


# --- Demo ---
bank = Bank("ABC Bank")
c1   = Customer("Raj", "C001")
acc1 = BankAccount("A001", 5000)
c1.set_account(acc1)
bank.add_customer(c1)
acc1.deposit(2000)
acc1.withdraw(1000)
bank.show_all_customers()

