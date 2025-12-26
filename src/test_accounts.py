import unittest
from savings import SavingsAccount
from current import CurrentAccount

class TestSavingsAccount(unittest.TestCase):

    def setUp(self):
        self.acc = SavingsAccount("Teja", 1000, 101)

    def test_deposit(self):
        self.acc.deposit(500)
        self.assertEqual(self.acc.balance, 1500)

    def test_withdraw(self):
        self.acc.withdraw(100)
        self.assertNotEqual(self.acc.balance, 700)

    def test_interest(self):
        interest = self.acc.calculate_interest()
        self.assertEqual(interest, 40.0)
        self.assertEqual(self.acc.balance, 1040.0)


class TestCurrentAccount(unittest.TestCase):

    def setUp(self):
        self.acc = CurrentAccount("Teja", 2000, 102)

    def test_interest(self):
        self.assertEqual(self.acc.calculate_interest(), 0.0)

    def test_withdraw(self):
        self.acc.withdraw(500)
        self.assertEqual(self.acc.balance, 1500)


if __name__ == "__main__":
    unittest.main()
