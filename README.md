# 🏦 Python Banking Management System

## 📌 Project Overview
Python Banking Management System is an object-oriented banking application built using Python. It allows users to create and manage bank accounts, perform deposits and withdrawals, check account balances, and track transaction history.

The application supports Savings and Current Accounts, with data persistence using JSON files. It provides both a command-line interface (CLI) and a web-based interface built with Streamlit.

The project focuses on practical implementation of Object-Oriented Programming concepts, data handling, input validation, and software testing.

## ✨ Features- Create and manage Savings and Current Accounts.
- Deposit and withdraw money.
- Account balance inquiry.
- Account-specific transaction history.
- Automatic generation of unique Account IDs and Transaction IDs.
- Persistent data storage using JSON.
- Decimal-based financial calculations for accurate money handling.
- Interactive web interface using Streamlit.
- Command-line interface for banking operations.
- Unit testing using Pytest.

## 🛠️ Tech Stack
| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Object-Oriented Programming | Code organization using classes, inheritance, abstraction and encapsulation |
| Streamlit | Web-based user interface |
| JSON | Persistent storage of accounts and transactions |
| Decimal | Accurate financial calculations |
| Pytest | Unit testing and validation |
| Git & GitHub | Version control and project hosting |

## 📂 Project Structure
```text
oop_banking_system/
│
├── data/
│   ├── accounts.json          # Stores bank account data
│   └── transactions.json      # Stores transaction records
│
├── tests/
│   ├── test_account.py        # Tests account classes and operations
│   ├── test_bank.py           # Tests banking operations
│   └── test_storage.py        # Tests JSON data storage and retrieval
│
├── account.py                 # Defines BankAccount, SavingsAccount and CurrentAccount
├── app.py                     # Streamlit-based web interface
├── bank.py                    # Handles banking operations and account management
├── main.py                    # Command-line interface
├── storage.py                 # Handles JSON data persistence
├── transaction.py             # Defines the Transaction class
│
├── README.md                  # Project documentation
└── requirements.txt           # Project dependencies
```

### File Descriptions

- **account.py:** Implements account classes using abstraction, inheritance and encapsulation.
- **app.py:** Provides an interactive web interface using Streamlit.
- **bank.py:** Manages account creation, deposits, withdrawals and transaction history.
- **main.py:** Provides a menu-driven command-line interface.
- **storage.py:** Handles saving and loading account and transaction data using JSON.
- **transaction.py:** Defines the structure of individual banking transactions.
- **data/:** Stores account and transaction records.
- **tests/:** Contains automated tests written using Pytest.
```

## ⚙️ Installation
### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd oop_banking_system
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

To launch the command-line application:

```bash
python main.py
```

To launch the Streamlit web application:

```bash
streamlit run app.py
```

## 🚀 Usage
The Banking Management System provides two ways to interact with the application:

### 1. Command-Line Interface (CLI)

Run `main.py` to launch the menu-driven banking system.

Users can:
- Create Savings and Current Accounts.
- Check account balances.
- Deposit and withdraw money.
- View all registered accounts.
- Check account-specific transaction history.
- Exit the application.

### 2. Web Interface (Streamlit)

Run the following command to launch the web application:

```bash
streamlit run app.py
```

The web interface provides the following sections:

- **Dashboard:** View account statistics and account overview.
- **Create Account:** Register a new bank account.
- **Account Details:** Search and view account information.
- **Transactions:** Perform deposits and withdrawals.
- **Transaction History:** View transaction records for a specific account.

Account and transaction data are stored in JSON files, allowing information to persist between application runs.

## 🧪 Testing
The project uses **Pytest** for automated unit testing to verify the correctness of banking operations, account management and data persistence.

### Run Tests

From the project root directory, execute:

```bash
pytest -v
```

### Test Coverage

The test suite includes 32 tests covering:

- **Account Testing:** Deposits, withdrawals, balance validation and account-specific withdrawal limits.
- **Bank Testing:** Account creation, deposits, withdrawals, balance inquiries and transaction history.
- **Storage Testing:** Saving and loading account and transaction data using JSON files.
- **Error Scenarios:** Invalid inputs, insufficient balances, missing files and invalid JSON data.

**Current Test Results:** 32 tests passed successfully.

## 📸 Screenshots
### Dashboard
Displays an overview of the banking system, including total accounts, deposits, transactions and account details.

![Dashboard](practical_python\oop_banking_system\screenshots\bank_dashboard.png)

### Create Account
Allows users to create a new Savings or Current Account by entering their details.

![Create Account](practical_python\oop_banking_system\screenshots\bank_dashboard.png)

### Transaction History
Allows users to search for an account and view its transaction history.

![Transaction History](practical_python\oop_banking_system\screenshots\bank_dashboard.png)

## 🔮 Future Improvements

- User authentication and secure login system.
- Role-based access for customers and administrators.
- Password hashing and improved data security.
- Database integration using SQLite or PostgreSQL.
- Export transaction history as PDF or CSV.
- Improved dashboard with financial charts and analytics.
- Account statements and downloadable reports.
- Deployment of the Streamlit application for online access.