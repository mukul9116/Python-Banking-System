import json
from storage import save_accounts,load_transactions, load_accounts, save_transactions
from account import SavingsAccount
from decimal import Decimal
from transaction import Transaction

# pytest -v tests/test_storage.py

def test_save_accounts(tmp_path):
    account = SavingsAccount("ACC001", "Gajendra", Decimal("5000"))

    file_path = tmp_path / "accounts.json"

    save_accounts([account], file_path)

    assert file_path.exists()

    with open(file_path, "r") as file:
        data = json.load(file)

    assert isinstance(data, list)

def test_load_accounts(tmp_path):
    account = SavingsAccount("ACC001", "Gajendra", Decimal("5000"))
    
    file_path = tmp_path / "accounts.json"
    
    save_accounts([account], file_path)

    account_data = load_accounts(file_path)

    assert isinstance(account_data, list)
    assert len(account_data) == 1
    assert account_data[0].account_id == "ACC001"
    assert account_data[0].balance == Decimal("5000")
    assert isinstance(account_data[0].balance, Decimal)

def test_load_accounts_missing_file(tmp_path):
    file_path = tmp_path/ "xyz"

    account_data = load_accounts(file_path)
    assert account_data == []

def test_load_accounts_invalid_json(tmp_path):
    file_path = tmp_path / "xyz.json"

    account_data = load_accounts(file_path)
    assert account_data == []

def test_save_transactions(tmp_path):
    transaction = Transaction("TXN001","ACC001","deposit",Decimal("2000"),"15-12-2026 10:30 AM")
    
    file_path = tmp_path / "transactions.json"
    save_transactions([transaction], file_path)

    assert file_path.exists()

    with open(file_path, "r") as file:
        data = json.load(file)

    assert data[0]["amount"] == "2000"

def test_load_transactions(tmp_path):
    transaction = Transaction("TXN001","ACC001","deposit",Decimal("2000"),"15-12-2026 10:30 AM")

    file_path = tmp_path /"transactions.json"
    save_transactions([transaction], file_path)

    transaction_data = load_transactions(file_path)

    assert isinstance(transaction_data, list)
    assert len(transaction_data) == 1
    assert transaction_data[0].transaction_id == "TXN001"
    assert transaction_data[0].account_id == "ACC001"
    assert transaction_data[0].transaction_type == "deposit"
    assert transaction_data[0].amount == Decimal("2000")
    assert isinstance(transaction_data[0].amount, Decimal)

def test_load_transactions_missing_file(tmp_path):
    file_path = tmp_path/ "xyz"

    transaction_data = load_transactions(file_path)
    assert transaction_data == []

def test_load_transactions_invalid_json(tmp_path):
    file_path = tmp_path / "xyz.json"

    transaction_data = load_transactions(file_path)
    assert transaction_data == []