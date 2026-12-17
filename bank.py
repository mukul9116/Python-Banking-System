from account import SavingsAccount, CurrentAccount
from storage import load_accounts,save_accounts, load_transactions, save_transactions
from transaction import Transaction
from datetime import datetime
import uuid

class Bank:

    def __init__(self):
        self.accounts = []
        self.transactions = []

    def add_account(self, account):
        self.accounts.append(account)

    def load_data(self, account_file_path):
        self.accounts = load_accounts(account_file_path)

    def save_data(self, account_file_path):
        save_accounts(self.accounts, account_file_path)  

    def create_account(self, name, account_type, balance):
        account_id = f"ACC-{uuid.uuid4().hex[:6].upper()}"

        class_mapping = {
            "savingsaccount": SavingsAccount,
            "currentaccount":CurrentAccount
        }

        unique_ids = set()

        for account in self.accounts:
            acc_id = account.account_id
            unique_ids.add(acc_id)

        if account_id in unique_ids:
            print("Account Already Exists!!")
            return None
        else:
            if account_type.lower() not in class_mapping:
                print("Invalid Account Type!!")
                return None
            else:
                self.accounts.append(class_mapping[f"{account_type}".lower()](account_id, name, balance))
                return account_id

    def find_account(self, account_id):

        for account in self.accounts:
            if(account.account_id == account_id):
                return account
            
        return None

    def deposit(self, account_id, amount):

        account = self.find_account(account_id)
        if (account is None):
            return False
        
        success = account.deposit(amount)

        if(success):
            self.record_transaction(account_id = account_id, transaction_type = "Deposit", amount = amount)
            return True

        return False
    

    def withdraw(self, account_id, amount):

        account = self.find_account(account_id)

        if(account is None):
            return False
        
        success = account.withdraw(amount)

        if(success):
            self.record_transaction(account_id = account_id, transaction_type = "Withdraw", amount = amount)
            return True

        return False
        
    def check_balance(self, account_id):

        account = self.find_account(account_id)

        if(account):
            return account.balance
        
        return None

    def get_all_accounts(self):
        return self.accounts

    def record_transaction(self, account_id, transaction_type, amount):

        transaction_id = f"TXN-{uuid.uuid4().hex[:6].upper()}"

        current_time = datetime.now().strftime("%d-%m-%Y %I:%M %p")

        self.transactions.append(Transaction(transaction_id, account_id, transaction_type, amount, current_time))

    def load_transaction_data(self, transaction_file_path):
        self.transactions = load_transactions(transaction_file_path)

    def save_transaction_data(self , transaction_file_path):
        save_transactions(self.transactions, transaction_file_path)

    def get_transaction_history(self, account_id):

        transaction_history_list = []

        for transaction in self.transactions:

            if(transaction.account_id == account_id):
                transaction_history_list.append(transaction)

        return transaction_history_list

        
    

            
        





