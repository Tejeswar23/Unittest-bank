from account import Account

class SavingsAccount(Account):
    INTEREST_RATE = 0.04  

    def calculate_interest(self):
        interest = self.balance * self.INTEREST_RATE
        # using deposit to update balance safely
        super().deposit(interest)
        return interest
