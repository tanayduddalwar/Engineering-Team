
import unittest
from accounts import Account, InsufficientFundsError, InsufficientSharesError, InvalidSymbolError, get_share_price
from unittest.mock import patch

class TestAccountClass(unittest.TestCase):
    def setUp(self):
        self.account = Account('test_user', 10000.0)

    def test_init(self):
        self.assertEqual(self.account.user_id, 'test_user')
        self.assertEqual(self.account.balance, 10000.0)
        self.assertEqual(self.account.holdings, {})
        self.assertEqual(len(self.account.transactions), 1)
        self.assertEqual(self.account.transactions[0]['type'], 'deposit')

    def test_init_with_negative_deposit(self):
        with self.assertRaises(ValueError):
            Account('test_user', -100.0)

    def test_deposit(self):
        initial_balance = self.account.balance
        amount = 5000.0
        result = self.account.deposit(amount)
        self.assertEqual(result, initial_balance + amount)
        self.assertEqual(self.account.balance, initial_balance + amount)
        self.assertEqual(len(self.account.transactions), 2)
        self.assertEqual(self.account.transactions[1]['type'], 'deposit')

    def test_deposit_negative_amount(self):
        with self.assertRaises(ValueError):
            self.account.deposit(-100.0)

    def test_withdraw(self):
        amount = 5000.0
        self.account.deposit(amount)
        result = self.account.withdraw(amount)
        self.assertEqual(result, 10000.0)
        self.assertEqual(self.account.balance, 10000.0)
        self.assertEqual(len(self.account.transactions), 3)
        self.assertEqual(self.account.transactions[2]['type'], 'withdrawal')

    def test_withdraw_insufficient_funds(self):
        with self.assertRaises(InsufficientFundsError):
            self.account.withdraw(15000.0)

    def test_withdraw_negative_amount(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(-100.0)

    @patch('accounts.get_share_price')
    def test_buy_shares(self, mock_get_share_price):
        mock_get_share_price.return_value = 100.0
        symbol = 'TEST'
        quantity = 5
        cost = 100.0 * quantity
        result_holdings, result_balance = self.account.buy_shares(symbol, quantity)
        self.assertEqual(result_holdings, {symbol: quantity})
        self.assertEqual(result_balance, 10000.0 - cost)
        self.assertEqual(len(self.account.transactions), 2)
        self.assertEqual(self.account.transactions[1]['type'], 'buy')

    @patch('accounts.get_share_price')
    def test_buy_shares_insufficient_funds(self, mock_get_share_price):
        mock_get_share_price.return_value = 100.0
        with self.assertRaises(InsufficientFundsError):
            self.account.buy_shares('TEST', 100000)

    @patch('accounts.get_share_price')
    def test_buy_shares_invalid_symbol(self, mock_get_share_price):
        mock_get_share_price.return_value = None
        with self.assertRaises(InvalidSymbolError):
            self.account.buy_shares('INVALID', 5)

    @patch('accounts.get_share_price')
    def test_sell_shares(self, mock_get_share_price):
        mock_get_share_price.return_value = 100.0
        # First, buy shares
        self.account.buy_shares('TEST', 5)
        quantity = 3
        revenue = 100.0 * quantity
        result_holdings, result_balance = self.account.sell_shares('TEST', quantity)
        self.assertEqual(result_holdings, {'TEST': 2})
        self.assertEqual(result_balance, 10000.0 - (500.0 - revenue))
        self.assertEqual(len(self.account.transactions), 3)
        self.assertEqual(self.account.transactions[2]['type'], 'sell')

    def test_sell_shares_insufficient(self):
        with self.assertRaises(InsufficientSharesError):
            self.account.sell_shares('TEST', 5)

    def test_get_holdings(self):
        self.assertEqual(self.account.get_holdings(), {})
        self.account.buy_shares('AAPL', 5)
        self.assertEqual(self.account.get_holdings(), {'AAPL': 5})

    def test_get_balance(self):
        self.assertEqual(self.account.get_balance(), 10000.0)

    def test_get_profit_loss(self):
        # Initially, no profit/loss since starting with a deposit
        self.assertEqual(self.account.get_profit_loss(), 0)

    def test_get_transaction_history(self):
        self.assertEqual(len(self.account.get_transaction_history()), 1)
        self.account.deposit(5000.0)
        self.assertEqual(len(self.account.get_transaction_history()), 2)

if __name__ == '__main__':
    unittest.main()
