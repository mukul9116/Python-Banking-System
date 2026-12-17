import streamlit as st
from pathlib import Path
from bank import Bank
from decimal import Decimal

bank = Bank()

account_file_path = Path('data/accounts.json')
transaction_file_path = Path('data/transactions.json')

bank.load_data(account_file_path)
bank.load_transaction_data(transaction_file_path)

if "account" not in st.session_state:
    st.session_state.account = None

st.set_page_config(page_title="Python Bank!", layout="wide", page_icon="🏦")

st.title("Welcome To Python Bank!!")

st.sidebar.title("Navigation🧭")


menu = ['Dashboard', 'Create Account','Account Details', 'Transactions', 'Transaction History']

selected_page = st.sidebar.radio("Navigation Menu", menu)

if(selected_page == "Dashboard"):
    st.header("Bank Dashboard")

    col1, col2, col3 = st.columns(3)

    total_accounts = len(bank.get_all_accounts())
    col1.metric("Total Accounts: ", total_accounts)

    total_deposits = sum(account.balance for account in bank.get_all_accounts())
    col2.metric("Total Deposits: ", total_deposits)

    total_transactions = len(bank.transactions)
    col3.metric("Total Transactions: ", total_transactions)

    account_data = []
    for account in bank.get_all_accounts():

        account_info = {
            'Account_id': account.account_id,
            'Account_Holder_Name':account.name,
            'Account_type':  type(account).__name__ ,
            'Account_balance':account.balance
        }

        account_data.append(account_info)

    st.dataframe(account_data)

elif(selected_page == "Create Account"):
    st.header("Create a New Bank Account!")

    with st.form("Create Account"):

        name = st.text_input("Full Name", max_chars=20, placeholder="Enter Your Name")

        account_type_list = ["SavingsAccount", "CurrentAccount"]
        account_type = st.selectbox("Account Type", account_type_list)

        amount = st.number_input("Amount", min_value=0, max_value=1000000, step=100)

        submitted = st.form_submit_button("Submit")

        if(submitted):
            account_id = bank.create_account(name, account_type, amount)
            bank.save_data(account_file_path)

            st.success("Account Created Successfully!!")

            st.write("Your Account ID: ", account_id)
                
elif(selected_page == 'Account Details'):
    st.header("Account Details")

    account_id = st.text_input("Account ID", max_chars=12, placeholder = "Enter Your Account ID")

    if st.button("🔍Search"):
        account = bank.find_account(account_id)

        if(account is not None):
            st.write("Account Holder Name: ", account.name)
            st.write("Account Type: ", type(account).__name__)
            st.write("Account Balance: ", account.balance)

        else:
            st.warning("Incorrect Account ID!!")

elif(selected_page == "Transactions"):
    st.header("Bank Transactions")

    account_id = st.text_input("Account ID", max_chars=12, placeholder="Enter Your Account ID")

    if st.button("🔍Search"):
        st.session_state.account = bank.find_account(account_id)   

        if(st.session_state.account is None):
            st.warning("Incorrect Account ID")
    
    if(st.session_state.account is not None):
        account = st.session_state.account

        with st.form("Submit"):

            options = ["Deposit", "Withdraw"]
            action = st.selectbox("Action", options)

            amount = st.number_input("Amount", min_value= float(100), format="%.2f")
                    
            submitted = st.form_submit_button("Submit")

            if(submitted):
                amount = Decimal(str(amount))

                if(action == "Deposit"):
                    success = bank.deposit(account.account_id, amount)

                    if(success):
                        st.info("Amount Successfully Deposited In Your Account!!")

                        bank.save_data(account_file_path)
                        bank.save_transaction_data(transaction_file_path)
                            
                    else:
                        st.error("Deposit failed!")

                elif(action == "Withdraw"):
                    success = False

                    if(type(account).__name__ == "SavingsAccount" and amount <= float(20000)):
                        success = bank.withdraw(account.account_id, amount)

                    elif(type(account).__name__ == "CurrentAccount" and amount < float(account.balance)):
                        success = bank.withdraw(account.account_id, amount)

                    else:
                        st.error("Withdrawal failed, Please Check the Account Withdrawal Limit!!")
                            
                    if(success):
                        st.info("Amount Successfully Withdrawed from Your Account!!")

                        bank.save_data(account_file_path)
                        bank.save_transaction_data(transaction_file_path)

elif(selected_page == 'Transaction History'):
    st.header("Transaction History")

    account_id = st.text_input("Account ID", max_chars=12, placeholder="Enter Your Account ID")

    if st.button("Search"):
        transactions = bank.get_transaction_history(account_id)

        st.write("Total Transactions:", len(transactions))

        transaction_data = []

        for transaction in transactions:

            transaction_info = {
                "transaction_id": transaction.transaction_id,
                "account_id": transaction.account_id,
                "transaction_type": transaction.transaction_type,
                "amount": transaction.amount,
                "time": transaction.time
            }

            transaction_data.append(transaction_info)

        st.dataframe(transaction_data)
