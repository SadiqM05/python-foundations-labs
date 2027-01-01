class BankAccount:
    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        self.owner = owner
        self._balance = balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            print(f"Deposited ${amount}. New balance is ${self._balance}.")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > 0 and amount <= self._balance:
            self._balance -= amount
            print(f"Withdrew ${amount}. New balance is ${self._balance}.")
        elif amount > self._balance:
            print("Insufficient funds for withdrawal.")
        else:
            print("Withdrawal amount must be positive.")

    def get_balance(self):
        return self._balance


class SavingsAccount(BankAccount):
    def __init__(self, owner, balance=0, interest_rate=0.02):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self._balance * self.interest_rate
        self._balance += interest
        print(f"Applied interest of ${interest:.2f}. New balance is ${self._balance:.2f}.")


class CheckingAccount(BankAccount):
    def __init__(self, owner, balance=0, overdraft_limit=100):
        super().__init__(owner, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if amount > 0 and amount <= self._balance + self.overdraft_limit:
            self._balance -= amount
            print(f"Withdrew ${amount}. New balance is ${self._balance}.")
        elif amount > self._balance + self.overdraft_limit:
            print("Exceeded overdraft limit for withdrawal.")
        else:
            print("Withdrawal amount must be positive.")

def main():
    account1 = BankAccount("John Doe", 100)
    account2 = BankAccount("Jane Smith", 50)

    print(f"Account 1 balance: ${account1.get_balance()}")
    print(f"Account 2 balance: ${account2.get_balance()}")

    account1.deposit(20)
    account2.deposit(20)

    print(f"Account 1 balance: ${account1.get_balance()}")
    print(f"Account 2 balance: ${account2.get_balance()}")

    savings = SavingsAccount("Sadiq", 1000, 0.05)

    savings.deposit(500)
    print(savings.get_balance())

    savings.add_interest()
    print(savings.get_balance())

    checking = CheckingAccount("Sadiq")

    checking.withdraw(50)
    checking.withdraw(100)
    checking.withdraw(50)
    checking.withdraw(1)
    checking.withdraw(-20)
    print(checking.get_balance())

if __name__ == "__main__":
    main()