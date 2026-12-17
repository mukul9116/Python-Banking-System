from abc import ABC,abstractmethod
from decimal import Decimal

class BankAccount(ABC):

    def __init__(self, account_id, name, balance):
        self.account_id = account_id
        self.name = name
        if(balance >= 0):
            self.__balance = balance
        else:
            raise ValueError("Invalid balance!!")

    def deposit(self, amount):
        if(amount > 0):
            self.__balance += amount
            return True

        return False
    @abstractmethod
    def withdraw(self, amount):
        pass

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, amount):
        if(amount >= 0):
            self.__balance = amount
        else:
            print("Invalid Amount!!")


class SavingsAccount(BankAccount):

    def withdraw(self, amount):
        if(amount > 0 and amount <= self.balance and amount <= 20000):
            self.balance -= amount
            return True
        elif(amount > 20000):
            print("maximum withdrawable amount is 20000")
            return False
        else:
            return False 

class CurrentAccount(BankAccount):

    def withdraw(self, amount):
        if(amount > 0 and amount <= self.balance):
            self.balance -= amount
            return True
        else:
            return False 

        