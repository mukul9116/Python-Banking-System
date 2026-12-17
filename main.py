from bank import Bank
from decimal import Decimal, InvalidOperation

print(50*'=', "Welcome to Python Bank!!", '='*50)

bank = Bank()
bank.load_data('data/accounts.json')
bank.load_transaction_data('data/transactions.json')

while(True):
    print("1. Create Account\n2. Check Balance\n3. Deposit Money\n4. Withdraw Money\n5. View All Accounts\n6. Show Transaction History\n7. Exit. ")

    try:
        query = int(input("Enter Your Choice: "))       

    except(ValueError):
        print("Please Enter a Valid Number!!")
        continue

    if(query == 1):
    
        # for account name
        name = input("Enter Your Name: ")

        if(name.replace(" ", "").isalpha()):

            # for account_type
            print("1. SavingsAccount\n2. CurrentAccount")
    
            try:
                account_type_query = int(input("Enter Your Choice(1/2): "))

                if(account_type_query == 1):
                    account_type = "savingsaccount"
    
                elif(account_type_query == 2):
                    account_type = "currentaccount"
    
                else:
                    print("Enter a valid Number!!")
                    continue
            except(ValueError):
                print("Enter a valid Number!!")
                continue
    
            # for account balance
            try:
                balance = Decimal(input("Enter Account balance: "))

                if(balance < 0 or not balance.is_finite()):
                    print("Balance cannot have Negative value!!")
                    continue

            except(ValueError, InvalidOperation):
                print("Enter Valid Account Balance!!")
                continue
    
            account_id = bank.create_account(name, account_type, balance)

            if account_id:
                print(f"Account created successfully! Your Account ID: {account_id}")
                bank.save_data("data/accounts.json")

            else:
                print("Account creation failed!")

        else:
            print("Enter a Valid Name!!")

            
    elif(query == 2):

        account_id = input("Enter Your Account ID: ").upper()
        
        balance = bank.check_balance(account_id)
        if(balance is not None):
            print(f"Your Account balance is: {balance} rs")
        else:
            print("Requested Account Does not Exist!!")


    elif(query == 3):

        account_id = input("Enter Your Account ID: ").upper()

        try:
            deposit_amount = Decimal(input("Enter Amount to Depsoit: "))

            if(deposit_amount > 0 and deposit_amount.is_finite()):
                success = bank.deposit(account_id, deposit_amount)

                if(success):

                    bank.save_data("data/accounts.json")
                    bank.save_transaction_data("data/transactions.json")

                    print("Your amount deposited successfully!!")

                else:
                    print("Desposit Failed! Check Your account!!")

            else:
                print("Invalid Deposit Amount!!")

        except(ValueError, InvalidOperation):
            print("Invalid Deposit Amount!!")

        


    elif(query == 4):

        account_id = input("Enter Your Account ID: ").upper()

        try:
            withdrawal_amount = Decimal(input("Enter Your Withdrawal Amount: "))

            if(withdrawal_amount > 0 and withdrawal_amount.is_finite()):
                success = bank.withdraw(account_id, withdrawal_amount)

                if(success):
                    bank.save_data("data/accounts.json")
                    bank.save_transaction_data("data/transactions.json")
            
                    print(f"{withdrawal_amount} rs Withdrawed Successfully from Your Bank Account!!")

                else:
                    print("Withdrawal Failed! Check account or withdrawal limits.")
            else:
                print("Invalid Withdrawal Amount!!")

        except(ValueError):
            print("Invalid Withdrawal Amount!!")

    elif(query == 5):
        accounts_list = bank.get_all_accounts()

        if not accounts_list:

            print("NO Account Found!!")
            continue

        else:
            for account in accounts_list:
                print(account.account_id, account.name, account.__class__.__name__, account.balance)

    elif(query == 6):

        account_id = input("Enter Your Account ID: ").upper()

        transaction_history = bank.get_transaction_history(account_id)

        if not transaction_history:
            print("No transaction Found!!")

        else:
            for transaction in transaction_history:
                print(transaction.transaction_id, transaction.account_id, transaction.transaction_type, transaction.amount, transaction.time)

    elif(query == 7):
        break

    else:
        print("Enter a Valid Number!!")
