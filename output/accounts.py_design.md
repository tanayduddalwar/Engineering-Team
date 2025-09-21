**accounts.py Module Design**
====================================

**Classes and Functions**
---------------------------

### **1. `Account` Class**

* **Description**: Manages user accounts for the trading simulation platform.
* **Attributes**:
	+ `user_id` (str): Unique user identifier.
	+ `balance` (float): Current account balance.
	+ `holdings` (dict): Shares owned, keyed by symbol (e.g., AAPL, TSLA, GOOGL).
	+ `transactions` (list): Record of all transactions (deposits, withdrawals, buys, sells).
* **Methods**:

#### `__init__(self, user_id, initial_deposit=0.0)`
* Initializes a new account with the given `user_id` and optional `initial_deposit`.

#### `deposit(self, amount)`
* Adds `amount` to the account balance.
* **Returns**: Updated `balance`.
* **Raises**: `ValueError` if `amount` is negative.

#### `withdraw(self, amount)`
* Subtracts `amount` from the account balance, if sufficient funds exist.
* **Returns**: Updated `balance`.
* **Raises**: `InsufficientFundsError` if withdrawal would result in a negative balance.

#### `buy_shares(self, symbol, quantity)`
* Purchases `quantity` shares of `symbol` if the user can afford them.
* Updates `holdings` and `balance`.
* **Returns**: Updated `holdings` and `balance`.
* **Raises**: `InsufficientFundsError` if the user cannot afford the purchase.
* **Raises**: `InvalidSymbolError` if `symbol` is not recognized.

#### `sell_shares(self, symbol, quantity)`
* Sells `quantity` shares of `symbol` if the user owns them.
* Updates `holdings` and `balance`.
* **Returns**: Updated `holdings` and `balance`.
* **Raises**: `InsufficientSharesError` if the user doesn't own enough shares.
* **Raises**: `InvalidSymbolError` if `symbol` is not recognized.

#### `get_holdings(self)`
* **Returns**: Current `holdings` (dict).

#### `get_balance(self)`
* **Returns**: Current `balance`.

#### `get_profit_loss(self)`
* Calculates profit or loss from the initial deposit.
* **Returns**: Profit/Loss value.

#### `get_transaction_history(self)`
* **Returns**: List of all `transactions`.

### **2. `SharePriceHelper` Class (for test implementation)**

* **Description**: Provides a test implementation for share price retrieval.
* **Attributes**:
	+ `prices` (dict): Fixed prices for testing (e.g., AAPL, TSLA, GOOGL).
* **Methods**:

#### `get_share_price(self, symbol)`
* **Returns**: Fixed price for `symbol` (for testing purposes).

### **Custom Error Classes**

* `InsufficientFundsError`
* `InsufficientSharesError`
* `InvalidSymbolError`

### **External Dependency**

* `get_share_price(symbol)` function (to be replaced with a real price feed in production)