class BankAccount:
    def __init__(self, _balance=0, owner=None):
        self._balance = _balance
        self.owner = owner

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

def main():
    account1 = BankAccount(100, "John Doe")
    account2 = BankAccount(50, "Jane Smith")

    print(f"Account 1 balance: ${account1.get_balance()}")
    print(f"Account 2 balance: ${account2.get_balance()}")

    account1.deposit(50)
    account2.deposit(100)

    print(f"Account 1 balance: ${account1.get_balance()}")
    print(f"Account 2 balance: ${account2.get_balance()}")

if __name__ == "__main__":
    main()