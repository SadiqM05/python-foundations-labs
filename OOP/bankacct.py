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

def main():
    account1 = BankAccount("John Doe", 100)
    account2 = BankAccount("Jane Smith", 50)

    print(f"Account 1 balance: ${account1.get_balance()}")
    print(f"Account 2 balance: ${account2.get_balance()}")

    account1.deposit(20)
    account2.deposit(20)

    print(f"Account 1 balance: ${account1.get_balance()}")
    print(f"Account 2 balance: ${account2.get_balance()}")

if __name__ == "__main__":
    main()