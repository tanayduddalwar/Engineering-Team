
import streamlit as st
from accounts import Account

st.title('Trading Simulation Platform')

# Initialize Account
if 'account' not in st.session_state:
    st.session_state.account = Account('user123', 10000.0)

# Deposit/Withdraw Funds
st.header('Account Management')
funds_col1, funds_col2 = st.columns(2)
with funds_col1:
    with st.form('deposit_form'):
        deposit_amount = st.number_input('Deposit Amount', min_value=0.0, format='%f')
        if st.form_submit_button('Deposit'):
            try:
                st.session_state.account.deposit(deposit_amount)
                st.success('Deposit Successful')
            except Exception as e:
                st.error(str(e))

with funds_col2:
    with st.form('withdraw_form'):
        withdraw_amount = st.number_input('Withdraw Amount', min_value=0.0, format='%f')
        if st.form_submit_button('Withdraw'):
            try:
                st.session_state.account.withdraw(withdraw_amount)
                st.success('Withdrawal Successful')
            except Exception as e:
                st.error(str(e))

# Buy/Sell Shares
st.header('Share Transactions')
shares_col1, shares_col2 = st.columns(2)
with shares_col1:
    with st.form('buy_form'):
        symbol = st.selectbox('Select Stock Symbol', ['AAPL', 'TSLA', 'GOOGL'])
        buy_quantity = st.number_input('Quantity to Buy', min_value=0, format='%d')
        if st.form_submit_button('Buy Shares'):
            try:
                st.session_state.account.buy_shares(symbol, buy_quantity)
                st.success('Share Purchase Successful')
            except Exception as e:
                st.error(str(e))

with shares_col2:
    with st.form('sell_form'):
        symbol = st.selectbox('Select Stock Symbol to Sell', list(st.session_state.account.get_holdings().keys()) + ['AAPL', 'TSLA', 'GOOGL'])
        sell_quantity = st.number_input('Quantity to Sell', min_value=0, format='%d')
        if st.form_submit_button('Sell Shares'):
            try:
                st.session_state.account.sell_shares(symbol, sell_quantity)
                st.success('Share Sale Successful')
            except Exception as e:
                st.error(str(e))

# Account Information
st.header('Account Overview')
st.write('**Current Balance:** $', st.session_state.account.get_balance())
st.write('**Holdings:**', dict(st.session_state.account.get_holdings()))
st.write('**Profit/Loss:** $', st.session_state.account.get_profit_loss())
st.write('**Transaction History:**')
st.json(st.session_state.account.get_transaction_history())
