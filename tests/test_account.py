from account import SavingsAccount, CurrentAccount
from decimal import Decimal

def test_savings_deposit():
    account = SavingsAccount("ACC001", "Gajendra", Decimal("5000"))
    result = account.deposit(Decimal("1000"))

    assert result ==True
    assert account.balance == Decimal("6000")

def test_savings_invalid_deposit():
    account = SavingsAccount("ACC001", "Gajendra", Decimal("5000"))
    result = account.deposit(Decimal("0"))

    assert result == False
    assert account.balance == Decimal("5000")

def test_savings_valid_withdraw():
    account = SavingsAccount("ACC001", "Gajendra", Decimal("10000"))
    result = account.withdraw(Decimal("5000"))

    assert result == True
    assert account.balance == Decimal("5000")

def test_savings_invalid_withdraw():
    account = SavingsAccount("ACC001", "Gajendra", Decimal("10000"))
    result = account.withdraw(Decimal("15000"))

    assert result == False
    assert account.balance == Decimal("10000")

def test_savings_invalid_withdraw_limit():
    account = SavingsAccount("ACC001", "Gajendra", Decimal("50000"))
    result = account.withdraw(Decimal("25000"))

    assert result == False
    assert account.balance == Decimal("50000")

def test_current_valid_withdraw():
    account = CurrentAccount("ACC001", "Gajendra", Decimal("50000"))
    result = account.withdraw(Decimal("25000"))

    assert result == True
    assert account.balance == Decimal("25000")

def test_current_invalid_withdraw():
    account = CurrentAccount("ACC001", "Gajendra", Decimal("5000"))
    result = account.withdraw(Decimal("15000"))

    assert result == False
    assert account.balance == Decimal("5000")

def test_current_valid_withdraw_exact():
    account = CurrentAccount("ACC001", "Gajendra", Decimal("5000"))
    result = account.withdraw(Decimal("5000"))

    assert result == True
    assert account.balance == Decimal("0")

def test_current_invalid_withdraw_zero():
    account = CurrentAccount("ACC001", "Gajendra", Decimal("5000"))
    result = account.withdraw(Decimal("0"))

    assert result == False
    assert account.balance == Decimal("5000")

def test_current_invalid_withdraw_negative():
    account = CurrentAccount("ACC001", "Gajendra", Decimal("5000"))
    result = account.withdraw(Decimal("-500"))

    assert result == False
    assert account.balance == Decimal("5000")

