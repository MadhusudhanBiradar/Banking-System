<div align="center">

# 🏦 Bank Account Operations (Python OOP)

**A clean, object-oriented Python `BankAccount` class supporting deposits, withdrawals, balance checks, and input validation.**

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Paradigm](https://img.shields.io/badge/Paradigm-OOP-0284C7?style=for-the-badge)
![Dependencies](https://img.shields.io/badge/Dependencies-Zero-10B981?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-F59E0B?style=for-the-badge)

</div>

---

## 📌 Overview

This project implements a `BankAccount` class in Python to model basic banking operations with clear state handling and transaction guardrails. It enforces positive transaction amounts, blocks negative starting balances, and prevents overdrafts when withdrawal requests exceed available funds.

### ✨ Features & Methods
* **`__init__(account_holder, balance=0.0)`:** Initializes the account holder's name and starting balance; raises a `ValueError` if the initial balance is negative.
* **`deposit(amount)`:** Adds a positive deposit amount to `self.balance` and prints the updated balance.
* **`withdraw(amount)`:** Validates that the withdrawal amount is positive and within `self.balance`, then deducts funds and prints the remaining balance.
* **`display_balance()`:** Prints the account holder's name and current balance.

---

## 🏗️ Class Structure

```text
┌──────────────────────────────────────────────────────────┐
│                       BankAccount                        │
├──────────────────────────────────────────────────────────┤
│ Instance Variables                                       │
│  ├── account_holder : str                                │
│  └── balance        : float                              │
├──────────────────────────────────────────────────────────┤
│ Instance Methods                                         │
│  ├── deposit(amount)    ──▶ validates > 0, adds funds    │
│  ├── withdraw(amount)   ──▶ validates > 0 & <= balance   │
│  └── display_balance()  ──▶ prints holder & balance      │
└──────────────────────────────────────────────────────────┘
```

---

## 🚀 Getting Started

### Prerequisites
* **Python 3.8 or higher** installed on your machine.
* Check your version:
  ```bash
  python --version
  ```

### 📥 Download & Run

#### Option 1: Clone via Git
```bash
git clone [https://github.com/MadhsuudhanBiradar/bank-account-operations.git](https://github.com/MadhsuudhanBiradar/bank-account-operations.git)
cd bank-account-operations
python bank_account.py
```

#### Option 2: Download ZIP
1. Click **`<> Code`** on the repository page and choose **`Download ZIP`**.
2. Extract the archive and open a terminal in that folder.
3. Run the script:
   ```bash
   python bank_account.py
   ```

---

## 💻 Example Usage & Output

```python
from bank_account import BankAccount

account = BankAccount("Madhusudhan Biradar", 5000.0)
account.display_balance()

account.deposit(2500.0)
account.withdraw(1200.0)
account.withdraw(10000.0)  # Exceeds current balance
account.display_balance()
```

Sample terminal output:

```text
Account Holder: Madhusudhan Biradar | Current Balance: 5000.00
Deposited 2500.00. New balance: 7500.00
Withdrew 1200.00. Remaining balance: 6300.00
Insufficient balance! Withdrawal failed.
Account Holder: Madhusudhan Biradar | Current Balance: 6300.00
```

---

## 📂 Project Structure

```text
bank-account-operations/
├── bank_account.py   # BankAccount class and sample execution block
└── README.md         # Documentation and setup guide
```

---

## 🔮 Future Enhancements
* [ ] Add a transaction history log (`list` of timestamps, types, and amounts).
* [ ] Support account-to-account transfers between two `BankAccount` instances.
* [ ] Add unit tests using `pytest` or `unittest`.

---

## 👤 Author

**Madhusudhan Biradar**
* GitHub: [@MadhsuudhanBiradar](https://github.com/MadhsuudhanBiradar)
* LinkedIn: [Madhusudhan Biradar](https://www.linkedin.com/in/madhusudhan-biradar-35b9292a6)
* Email: [madhusudhanbiradar662@gmail.com](mailto:madhusudhanbiradar662@gmail.com)
