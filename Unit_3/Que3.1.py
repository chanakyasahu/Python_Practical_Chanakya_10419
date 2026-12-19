# Unit: 3
# Question: 3.1 - Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, account_number, name, balance=0):
        self._account_number = account_number
        self.name = name
        self.__balance = balance
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account(account_number):
        return account_number.isdigit() and len(account_number) >= 4

    def deposit(self, amount):
        if amount <= 0:
            print("Enter an amount greater than zero.")
            return
        self.__balance += amount
        self.history.append("Deposited: " + str(amount))
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Enter an amount greater than zero.")
        elif amount > self.__balance:
            print("Insufficient balance. Overdraft not allowed.")
        else:
            self.__balance -= amount
            self.history.append("Withdrawn: " + str(amount))
            print("Withdrawal successful.")

    def transfer(self, other, amount):
        if amount <= 0 or amount > self.__balance:
            print("Invalid amount or insufficient balance.")
        else:
            self.__balance -= amount
            other.__balance += amount
            self.history.append(f"Transferred {amount} to {other._account_number}")
            other.history.append(f"Received {amount} from {self._account_number}")
            print("Transfer successful.")

    def show_details(self):
        print("Account:", self._account_number)
        print("Name:", self.name)
        print("Balance:", self.__balance)
        print("Transaction history:", self.history)

    @classmethod
    def update_interest_rate(cls, rate):
        if rate >= 0:
            cls.interest_rate = rate
        else:
            print("Interest rate cannot be negative.")

accounts = {}

while True:
    print("\n1.Create account  2.Deposit  3.Withdraw")
    print("4.Transfer  5.Show account  6.Update interest rate  7.Exit")
    try:
        choice = int(input("Enter choice: "))
    except ValueError:
        print("Enter a valid choice.")
        continue

    if choice == 1:
        acc_no = input("Enter account number (at least 4 digits): ")
        if not BankAccount.validate_account(acc_no) or acc_no in accounts:
            print("Invalid or already existing account number.")
            continue
        name = input("Enter account holder name: ")
        accounts[acc_no] = BankAccount(acc_no, name)
        print("Account created.")

    elif choice in (2, 3, 5):
        acc_no = input("Enter account number: ")
        if acc_no not in accounts:
            print("Account not found.")
            continue
        account = accounts[acc_no]
        if choice == 2:
            account.deposit(float(input("Enter deposit amount: ")))
        elif choice == 3:
            account.withdraw(float(input("Enter withdrawal amount: ")))
        else:
            account.show_details()

    elif choice == 4:
        sender = input("Sender account number: ")
        receiver = input("Receiver account number: ")
        if sender not in accounts or receiver not in accounts:
            print("Account not found.")
            continue
        amount = float(input("Enter transfer amount: "))
        accounts[sender].transfer(accounts[receiver], amount)

    elif choice == 6:
        BankAccount.update_interest_rate(float(input("New interest rate: ")))
        print("Current interest rate:", BankAccount.interest_rate)

    elif choice == 7:
        print("Total accounts:", BankAccount.total_accounts)
        break
    else:
        print("Invalid choice.")