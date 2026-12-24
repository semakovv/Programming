from OOP_tutor_for_bank_accouting_18_1 import BankAccount
import unittest
class TestBankAccount(unittest.TestCase):
    def setUp(self):
        self.account = BankAccount(100)
    def test_account_deposit(self):
        test_balance = 150
        self.account.deposit(50)
        self.assertEqual(self.account.balance, test_balance)
if __name__ == '__main__':
    unittest.main()
