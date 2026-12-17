from pathlib import Path
import json
from account import SavingsAccount, CurrentAccount
from transaction import Transaction
from decimal import Decimal

account_file_path = Path("data/accounts.json")
transaction_file_path = Path("data/transactions.json")

def load_accounts(account_file_path):

    try:
        with open(account_file_path, 'r', encoding = 'utf-8')as file:
            account_data = json.load(file)

            if isinstance(account_data, list):
                account_objects = []
                account_class = {
                    "SavingsAccount":SavingsAccount,
                    "CurrentAccount":CurrentAccount
                }
                for account in account_data:
                    account_objects.append(account_class[account['account_type']](account['account_id'], account['name'], Decimal(account['balance'])))
                
                return account_objects

            else:
                print("Error In loading the Account Data")
                return []

    except(FileNotFoundError):
        print("File Not Found!!")
        return []
    
    except(json.JSONDecodeError):
        print("Error in Importing The Json File!!")
        return []


def save_accounts(accounts, account_file_path):

    account_data = []

    for account in accounts:

        account_info = {
            "account_id": account.account_id,
            "name": account.name,
            "account_type": account.__class__.__name__,
            "balance": str(account.balance)
        }

        account_data.append(account_info)

    with open(account_file_path, 'w', encoding = 'utf-8') as file:
        json.dump(account_data, file, indent = 4)
        

def load_transactions(transaction_file_path):

    try:
        with open(transaction_file_path, 'r', encoding = 'utf-8') as file:
            transaction_data = json.load(file)

            if isinstance(transaction_data, list):

                transaction_objects = []
                for transaction in transaction_data:
                    transaction_objects.append(Transaction(transaction['transaction_id'], transaction['account_id'], transaction['transaction_type'], Decimal(transaction['amount']), transaction['time']))

                return transaction_objects

            else:
                print("Error In Loading the Transaction Data!!")
    
    except(FileNotFoundError):
        print("File Not Found!!")
        return []
        
    except(json.JSONDecodeError):
        print("Error in Importing The Json File!!")
        return []
    
    
    
def save_transactions(transactions, transaction_file_path):

    transaction_data = []

    for transaction in transactions:

        transaction_info = {
            'transaction_id': transaction.transaction_id,
            'account_id': transaction.account_id,
            'transaction_type': transaction.transaction_type,
            'amount': str(transaction.amount),
            'time': transaction.time
        }

        transaction_data.append(transaction_info)

    with open(transaction_file_path, 'w', encoding = 'utf-8') as file:
        json.dump(transaction_data, file, indent = 4)


    