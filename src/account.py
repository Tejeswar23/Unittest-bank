from abc import ABC, abstractmethod

class Account(ABC):
    def __init__(self, name, balance, account_no):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative")

        self.name = name
        self.__account_no = account_no
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")

        self.__balance += amount
        return self.__balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")

        if amount > self.__balance:
            raise ValueError("Insufficient balance")

        self.__balance -= amount
        return self.__balance

    @abstractmethod
    def calculate_interest(self):
        pass

    def __str__(self):
        return (
            f"Account No : {self.__account_no}\n"
            f"Account Name : {self.name}\n"
            f"Balance : {self.__balance}"
        )
