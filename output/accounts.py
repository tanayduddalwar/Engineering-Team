
import functools

# Custom Error Classes

class InsufficientFundsError(Exception): pass

class InsufficientSharesError(Exception): pass

class InvalidSymbolError(Exception): pass

# SharePriceHelper Class (for test implementation)

class SharePriceHelper:
    def __init__(self):
        self.prices = {
            'AAPL': 150.0,
            'TSLA': 700.0,
            'GOOGL': 2500.0
        }

    def get_share_price(self, symbol):
        return self.prices.get(symbol, None)

# External Dependency (Test Implementation)

def get_share_price(symbol):
    share_price_helper = SharePriceHelper()
    return share_price_helper.get_share_price(symbol)

# Account Class

class Account:
    def __init__(self, user_id, initial_deposit=0.0):
        if initial_deposit < 0:
            raise ValueError('Initial deposit cannot be negative.')
        self.user_id = user_id
        self.balance = initial_deposit
        self.holdings = {}
        self.transactions = []
        if initial_deposit > 0:
            self.transactions.append({'type': 'deposit', 'amount': initial_deposit})

    def deposit(self, amount):
        if amount < 0:
            raise ValueError('Deposit amount cannot be negative.')
        self.balance += amount
        self.transactions.append({'type': 'deposit', 'amount': amount})
        return self.balance

    def withdraw(self, amount):
        if amount < 0:
            raise ValueError('Withdrawal amount cannot be negative.')
        if amount > self.balance:
            raise InsufficientFundsError('Insufficient funds for withdrawal.')
        self.balance -= amount
        self.transactions.append({'type': 'withdrawal', 'amount': amount})
        return self.balance

    def buy_shares(self, symbol, quantity):
        if quantity < 0:
            raise ValueError('Share quantity cannot be negative.')
        price = get_share_price(symbol)
        if price is None:
            raise InvalidSymbolError('Invalid symbol for share price retrieval.')
        cost = price * quantity
        if cost > self.balance:
            raise InsufficientFundsError('Insufficient funds to buy shares.')
        self.balance -= cost
        self.transactions.append({'type': 'buy', 'symbol': symbol, 'quantity': quantity, 'cost': cost})
        if symbol in self.holdings:
            self.holdings[symbol] += quantity
        else:
            self.holdings[symbol] = quantity
        return self.holdings, self.balance

    def sell_shares(self, symbol, quantity):
        if quantity < 0:
            raise ValueError('Share quantity cannot be negative.')
        if symbol not in self.holdings or self.holdings[symbol] < quantity:
            raise InsufficientSharesError('Insufficient shares to sell.')
        price = get_share_price(symbol)
        if price is None:
            raise InvalidSymbolError('Invalid symbol for share price retrieval.')
        revenue = price * quantity
        self.balance += revenue
        self.transactions.append({'type': 'sell', 'symbol': symbol, 'quantity': quantity, 'revenue': revenue})
        self.holdings[symbol] -= quantity
        if self.holdings[symbol] == 0:
            del self.holdings[symbol]
        return self.holdings, self.balance

    def get_holdings(self):
        return self.holdings

    def get_balance(self):
        return self.balance

    def get_profit_loss(self):
        # Assuming initial deposit is the first transaction
        initial_deposit = next((t['amount'] for t in self.transactions if t['type'] == 'deposit'), 0)
        return self.balance - initial_deposit

    def get_transaction_history(self):
        return self.transactions

# Example Usage:
account = Account('user123', 10000.0)
print(account.buy_shares('AAPL', 5))
print(account.sell_shares('AAPL', 2))
print(account.get_holdings())
print(account.get_balance())
print(account.get_profit_loss())
print(account.get_transaction_history())
