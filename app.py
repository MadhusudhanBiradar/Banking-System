class BankAccount:
    def __init__(self, account_holder: str, balance: float = 0.0):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        self.account_holder = account_holder
        self.balance = float(balance)

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            print("Deposit amount must be greater than zero.")
            return
        self.balance += amount
        print(f"Deposited {amount:.2f}. New balance: {self.balance:.2f}")

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")
            return
        if amount > self.balance:
            print("Insufficient balance! Withdrawal failed.")
            return
        self.balance -= amount
        print(f"Withdrew {amount:.2f}. Remaining balance: {self.balance:.2f}")

    def display_balance(self) -> None:
        print(f"Account Holder: {self.account_holder} | Current Balance: {self.balance:.2f}")


# Example usage
if __name__ == "__main__":
    account = BankAccount("Madhusudhan Biradar", 5000.0)
    account.display_balance()

    account.deposit(2500.0)
    account.withdraw(1200.0)
    account.withdraw(10000.0)  # Exceeds current balance
    account.display_balance()
