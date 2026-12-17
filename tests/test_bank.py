from bank import Bank
from decimal import Decimal
import pytest

@pytest.fixture
def bank():
    return Bank()

def test_create_savings_account(bank):
    account_id = bank.create_account("Gajendra", "savingsaccount", Decimal("5000"))

    assert bool(account_id) == True
    assert bool(bank.find_account(account_id)) == True
    assert bank.find_account(account_id).balance == Decimal("5000")

def test_create_invalid_account(bank):
    account_id = bank.create_account("Gajendra", "fixedaccount", Decimal("5000"))
    
    assert bool(account_id) == False
    assert bool(bank.find_account(account_id)) == False

def test_create_multiple_account(bank):
    account_1 = bank.create_account("Gajendra", "savingsaccount", Decimal("5000"))
    account_2 = bank.create_account("Gajendra", "savingsaccount", Decimal("5000"))

    assert account_1 != account_2
    assert len(bank.accounts) == 2
    assert bool(account_1) == True
    assert bool(account_2) == True
    assert bool(bank.find_account(account_1)) == True
    assert bool(bank.find_account(account_2)) == True
    assert bank.find_account(account_1).balance == Decimal("5000")
    assert bank.find_account(account_2).balance == Decimal("5000")

def test_bank_deposit(bank):
    account_id = bank.create_account("Gajendra", "savingsaccount", Decimal("5000"))
    result = bank.deposit(account_id, Decimal("5000"))
    transaction = bank.transactions[0]

    assert result == True
    assert len(bank.transactions) == 1
    assert bank.check_balance(account_id) == Decimal("10000")
    assert transaction.account_id == account_id
    assert transaction.transaction_type == "Deposit"
    assert transaction.amount == Decimal("5000")

def test_bank_failed_deposit(bank):
    account_id = bank.create_account("Gajendra", "savingsaccount", Decimal("5000"))
    result = bank.deposit(account_id, Decimal("0"))

    assert result == False
    assert len(bank.transactions) == 0
    assert bank.check_balance(account_id) == Decimal("5000")

def test_bank_withdraw(bank):
    account_id = bank.create_account("Gajendra", "savingsaccount", Decimal("5000"))
    result = bank.withdraw(account_id, Decimal("3000"))
    transaction = bank.transactions[0]

    assert result == True
    assert len(bank.transactions) == 1
    assert bank.check_balance(account_id) == Decimal("2000")
    assert transaction.account_id == account_id
    assert transaction.transaction_type == "Withdraw"
    assert transaction.amount == Decimal("3000")

def test_bank_failed_Withdraw(bank):
    account_id = bank.create_account("Gajendra", "savingsaccount", Decimal("5000"))
    result = bank.withdraw(account_id, Decimal("6000"))

    assert result == False
    assert len(bank.transactions) == 0
    assert bank.check_balance(account_id) == Decimal("5000")

def test_bank_balance(bank):
    account_id = bank.create_account("Gajendra", 'savingsaccount', Decimal("5000"))
    result = bank.check_balance(account_id)

    assert bool(result) == True
    assert result == Decimal("5000")

def test_bank_invalid_balance(bank):
    account_id = bank.create_account("Gajendra", 'savingsaccount', Decimal("5000"))
    result = bank.check_balance("ACCxxx")

    assert bool(account_id) == True
    assert result == None

def test_find_account(bank):
    account_id = bank.create_account("Gajendra", 'savingsaccount', Decimal("5000"))
    result = bank.find_account(account_id)

    assert bool(result) == True
    assert result.account_id == account_id 

def test_invalid_find_account(bank):
    account_id = bank.create_account("Gajendra", 'savingsaccount', Decimal("5000"))
    result = bank.find_account("accxxx")

    assert bool(account_id) == True
    assert result == None

def test_get_transaction_history(bank):
    account_1 = bank.create_account("Gajendra", "savingsaccount",  Decimal("5000"))
    bank.deposit(account_1, Decimal("5000"))

    account_2 = bank.create_account("Gajendra", "savingsaccount",  Decimal("5000"))
    bank.deposit(account_2, Decimal("10000"))

    result = bank.get_transaction_history(account_1)

    assert result[0].amount == Decimal("5000")
    assert len(result) == 1
    assert result[0].account_id == account_1

def test_get_all_accounts(bank):
    account_1 = bank.create_account("Gajendra", "savingsaccount",  Decimal("5000"))
    account_2 = bank.create_account("Gajendra", "savingsaccount",  Decimal("5000"))
    account_3 = bank.create_account("Gajendra", "currentaccount",  Decimal("5000"))

    result = bank.get_all_accounts()

    assert len(result) == 3  # done by commenting the all other functions
    account_list = [account_1, account_2, account_3]
    for i in range(len(result)):
        assert result[i].account_id == account_list[i]

def test_get_all_accounts_empty(bank):
    result = bank.get_all_accounts()

    assert result == []