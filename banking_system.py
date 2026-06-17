# Banking System in Python
# Features:
# - Deposit Money
# - Withdraw Money
# - Check Balance
# Skills Used:
# - Classes
# - OOP
# - File Handling

class BankAccount:
    def __init__(self):
        self.filename = "balance.txt"
        self.balance = self.load_balance()

    # Load balance from file
    def load_balance(self):
        try:
            with open(self.filename, "r") as file:
                return float(file.read())
        except FileNotFoundError:
            return 0.0

    # Save balance to file
    def save_balance(self):
        with open(self.filename, "w") as file:
            file.write(str(self.balance))

    # Deposit money
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.save_balance()
            print(f"✅ ₹{amount} deposited successfully.")
        else:
            print("❌ Invalid amount!")

    # Withdraw money
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            self.save_balance()
            print(f"✅ ₹{amount} withdrawn successfully.")
        else:
            print("❌ Insufficient balance!")

    # Check balance
    def check_balance(self):
        print(f"💰 Current Balance: ₹{self.balance:.2f}")


# Main Program
account = BankAccount()

while True:
    print("\n===== Banking System =====")
    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        amount = float(input("Enter amount to deposit: ₹"))
        account.deposit(amount)

    elif choice == "2":
        amount = float(input("Enter amount to withdraw: ₹"))
        account.withdraw(amount)

    elif choice == "3":
        account.check_balance()

    elif choice == "4":
        print("Thank you for using Banking System!")
        break

    else:
        print("❌ Invalid choice! Please try again.")
