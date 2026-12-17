import json
import os
from datetime import datetime

class BankAccount:
    def __init__(self, account_number, account_holder,balance =0 ):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance
        self.transactions = []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposite amount should be greate then zero (0)")
        self.balance += amount

        self.transactions.append({
            "type" : "Deposite",
            "amount" : amount,
            "balance" : self.balance,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        return "Deposit succesfully"

    def withdraw(self, amount):
        if amount <=0:
            raise ValueError("withrawl amount must be greater then zero")

        if amount > self.balance:
            raise ValueError("Insufficient Balance")

        self.balance -= amount
        
        self.transactions.append({
            "type" : "Withrawl",
            "amount" : amount,
            "balance" : self.balance,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        return "Withrawl succesfully"

    def check_balance(self):

        return self.balance

    def transaction_history(self):

        return self.transactions

    def to_dict(self):

        return {
            "account_number": self.account_number,
            "account_holder": self.account_holder,
            "balance": self.balance,
            "transactions": self.transactions
        }

    @classmethod
    def from_dict(cls, data):

        account = cls(
            data["account_number"],
            data["account_holder"],
            data["balance"]
        )

        account.transactions = data["transactions"]

        return account

# Banking system class 

class BankingSystem:

    def __init__(self, filename="bank_data.json"):

        self.filename = filename
        self.accounts = {}

        self.load_data()

    def load_data(self):

        if os.path.exists(self.filename):

            try:
                with open(self.filename, "r") as file:

                    data = json.load(file)

                    self.accounts = {
                        account_number: BankAccount.from_dict(account_data)
                        for account_number, account_data in data.items()
                    }

            except (json.JSONDecodeError, KeyError, TypeError, ValueError):
                raise ValueError("Bank data file is invalid or corrupted")

    def save_data(self):

        data = {
            account_number: account.to_dict()
            for account_number, account in self.accounts.items()
        }

        with open(self.filename, "w") as file:

            json.dump(data, file, indent=4)

    def create_account(self, account_number, account_holder):

        if not account_number.strip() or not account_holder.strip():
            raise ValueError("Account number and holder name cannot be empty")

        if account_number in self.accounts:
            raise ValueError("Account number already exists")

        account = BankAccount(account_number, account_holder)

        self.accounts[account_number] = account

        self.save_data()

        return "Account created successfully"

    def get_account(self, account_number):

        if account_number not in self.accounts:
            raise ValueError("Account not found")

        return self.accounts[account_number]

    def deposit_money(self, account_number, amount):

        account = self.get_account(account_number)

        result = account.deposit(amount)

        self.save_data()

        return result

    def withdraw_money(self, account_number, amount):

        account = self.get_account(account_number)

        result = account.withdraw(amount)

        self.save_data()

        return result

    def display_accounts(self):

        if not self.accounts:
            print("No accounts available")
            return

        for account in self.accounts.values():

            print("\nAccount Number:", account.account_number)
            print("Account Holder:", account.account_holder)
            print("Balance:", account.balance)
      

def main():

    bank = BankingSystem()

    while True:

        print("\n========== BANKING MANAGEMENT SYSTEM ==========")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. Transaction History")
        print("6. Display All Accounts")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()

        try:

            if choice == "1":

                account_number = input("Enter Account Number: ").strip()
                account_holder = input("Enter Account Holder Name: ").strip()

                print(bank.create_account(account_number, account_holder))

            elif choice == "2":

                account_number = input("Enter Account Number: ").strip()
                amount = float(input("Enter Deposit Amount: "))

                print(bank.deposit_money(account_number, amount))

                print("Updated Balance:",
                      bank.get_account(account_number).check_balance())

            elif choice == "3":

                account_number = input("Enter Account Number: ").strip()
                amount = float(input("Enter Withdrawal Amount: "))

                print(bank.withdraw_money(account_number, amount))

                print("Remaining Balance:",
                      bank.get_account(account_number).check_balance())

            elif choice == "4":

                account_number = input("Enter Account Number: ").strip()

                account = bank.get_account(account_number)

                print("\nAccount Holder:", account.account_holder)
                print("Account Number:", account.account_number)
                print("Available Balance:", account.check_balance())

            elif choice == "5":

                account_number = input("Enter Account Number: ").strip()

                account = bank.get_account(account_number)

                print("\n========== TRANSACTION HISTORY ==========")

                history = account.transaction_history()

                if not history:
                    print("No transactions found")

                else:
                    for transaction in history:

                        print("\nTransaction Type:", transaction["type"])
                        print("Amount:", transaction["amount"])
                        print("Balance:", transaction["balance"])
                        print("Date:", transaction["date"])

            elif choice == "6":

                bank.display_accounts()

            elif choice == "7":

                print("Thank you for using our Banking System")
                break

            else:

                print("Invalid choice. Please try again.")

        except ValueError as error:

            print("Error:", error)

        except (OSError, json.JSONDecodeError) as error:

            print("File error:", error)


main()
