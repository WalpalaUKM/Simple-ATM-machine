import time
import pwinput
from datetime import datetime

class BankAccount:
    def __init__(self,account_number,name,balance=0,pin="1234"):
        self.account_number = account_number
        self.name = name
        self.balance = balance
        self.pin = pin
        self.transactions =[]
        self._txn_counter = 1000
        self.daily_withdraw = 0
        self.daily_limit = 100000


        if balance>0:
            self._record_transaction("OPENING",balance)


    def _record_transaction(self,txn_type,amount):
        self._txn_counter+=1
        record ={
            "ref": f"TXN-{self._txn_counter}",
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "type": txn_type,
            "amount": amount,
            "balance": self.balance,
        }

        self.transactions.append(record)
        return record

    def verify_pin(self, entered_pin):
        return self.pin == entered_pin

    def deposit(self, amount):
        if amount <= 0:
            return False, "Invalid Amount", None
        self.balance += amount
        record = self._record_transaction("DEPOSIT", amount)
        return True, "Deposit successful.", record

    def withdraw(self,amount):
        if amount<=0:
            return False ,"Invalid Amount" ,None
        if amount>self.balance:
            return False,"Insufficient Balance.", None
        if self.daily_withdraw +amount > self.daily_limit:
            return False,f"Exceeds daily limit of LKR {self.daily_limit:,.0f}.", None
        else:
            self.daily_withdraw+=amount
            self.balance-=amount
            record = self._record_transaction("WITHDRAWAL", amount)
            return True, "Withdrawal successful.", record

        
    def transfer(self,target_account,amount):
        if target_account.account_number == self.account_number:
            return False,"Invalid transfer.",None
        if amount<=0:
            return False,"Invalid Amount",None
        if amount>self.balance:
            return False,"Insufficient balance",None

        self.balance-= amount
        record = self._record_transaction(f"TO {target_account.account_number}", amount)

        target_account.balance += amount
        target_account._record_transaction(f"FROM {self.account_number}", amount)

        return True, f"Transferred to {target_account.name}.", record

accounts = {
    "12345678": BankAccount("12345678", "Amila", 25000, "1234"),
    "87654321": BankAccount("87654321", "Kamal", 50000, "5678"),
    "11223344": BankAccount("11223344", "Nimal", 75000, "9876"),
    "55667788": BankAccount("55667788", "Saman", 100000, "2468")
}

class UserInterface:

    WIDTH = 56

    def __init__(self,account):
        self.account= account

    def _current_time(self):
        return datetime.now().strftime("%d %b %Y | %I:%M:%S %p")

    def _print_header(self, title):
        print("\n" + "=" * self.WIDTH)
        print(f"{'🏦  CITY NATIONAL ATM':^{self.WIDTH}}")
        print(f"{self._current_time():^{self.WIDTH}}")
        print("-" * self.WIDTH)
        print(f"{title:^{self.WIDTH}}")
        print("=" * self.WIDTH)


    def _animate_process(self,label):
        print()
        for step in range(1,11):
            bar = "█" * step + "░" * (10 - step)
            print(f"\r {label:<26} [{bar}] {step * 10}%", end="", flush=True)
            time.sleep(0.12)
        print("\n")

    def _pause(self):
        input(" Press [Enter] to return to the main menu...")

# TRANSACTION RECEIPT 

    def _print_receipt(self, record, message):
        print("-" * self.WIDTH)
        print(f"{'OFFICIAL TRANSACTION RECEIPT':^{self.WIDTH}}")
        print("-" * self.WIDTH)
        print(f" Reference      : {record['ref']}")
        print(f" Date & Time    : {record['time']}")
        print(f" Account Number : {self.account.account_number}")
        print(f" Account Holder : {self.account.name}")
        print(f" Transaction    : {record['type']}")
        print(f" Amount         : LKR {record['amount']:,.2f}")
        print(f" Status         : {message}")
        print("-" * self.WIDTH)
        print(f" Available Bal. : LKR {record['balance']:,.2f}")
        print("=" * self.WIDTH + "\n")

    # DEPOSIT

    def depositUI(self):
        self._print_header("CASH DEPOSIT")
        try:
            amount = float(input(" Enter deposit amount: LKR "))
            self._animate_process("Counting & verifying cash")

            success, message, record = self.account.deposit(amount)
            if success:
                self._print_receipt(record, message)
            else:
                print(f"\n [!] Error: {message}\n")
        except ValueError:
            print("\n [!] Invalid amount. Enter numbers only.\n")
        self._pause()

    # WITHDRAWAL

    def withdrawUI(self):
        self._print_header("CASH WITHDRAWAL")
        print(" [1] LKR 1,000.00       [4] LKR 10,000.00")
        print(" [2] LKR 2,000.00       [5] Custom Amount")
        print(" [3] LKR 5,000.00       [0] Cancel")
        print("-" * self.WIDTH)

        quick_amounts = {
            "1": 1000.0,
            "2": 2000.0,
            "3": 5000.0,
            "4": 10000.0,
        }

        choice = input(" Choose an option: ").strip()
        if choice == "0":
            print("\n [i] Withdrawal cancelled.\n")
            return

        try:
            if choice in quick_amounts:
                amount = quick_amounts[choice]
            elif choice == "5":
                amount = float(input(" Enter custom amount: LKR "))
            else:
                print("\n [!] Invalid selection.\n")
                self._pause()
                return

            self._animate_process("Processing & dispensing")
            success, message, record = self.account.withdraw(amount)
            if success:
                print(" >>> Please collect your cash <<<\n")
                self._print_receipt(record, message)
            else:
                print(f"\n [!] Transaction declined: {message}\n")
        except ValueError:
            print("\n [!] Invalid amount. Enter numbers only.\n")
        self._pause()

    # BALANCE INQUIRY

    def showBalanceUI(self):
        self._print_header("BALANCE INQUIRY")
        print(f" Account Holder : {self.account.name}")
        print(f" Account Number : {self.account.account_number}")
        print(f" Checked At     : {self._current_time()}")
        print("-" * self.WIDTH)
        print(f" Available Bal. : LKR {self.account.balance:,.2f}")
        print("=" * self.WIDTH + "\n")
        self._pause()

    # TRANSACTION HISTORY

    def showTransactionsUI(self):
        self._print_header("MINI STATEMENT")
        if not self.account.transactions:
            print(f"{'No transactions recorded yet.':^{self.WIDTH}}")
        else:
            print(f" {'Date & Time':<19} {'Type':<10} {'Amount':>11} {'Balance':>11}")
            print("-" * self.WIDTH)
            for txn in self.account.transactions:
                sign = "-" if txn["type"].startswith(("WITHDRAWAL", "TO ")) else "+"
                amount = f"{sign}{txn['amount']:,.0f}"
                balance = f"{txn['balance']:,.0f}"
                print(f" {txn['time']:<19} {txn['type']:<10} {amount:>11} {balance:>11}")

        print("-" * self.WIDTH)
        print(f" Current Balance: LKR {self.account.balance:,.2f}")
        print("=" * self.WIDTH + "\n")
        self._pause()

    # MAIN ATM MENU

    def start(self):
        while True:
            self._print_header(f"WELCOME, {self.account.name.upper()}")
            print(f" Account Number: {self.account.account_number}")
            print("\n [1] Deposit Cash")
            print(" [2] Withdraw Cash")
            print(" [3] Check Balance")
            print(" [4] View Transactions")
            print(" [5] Exit & Eject Card")
            print("-" * self.WIDTH)

            choice = input(" Select an option (1-5): ").strip()

            if choice == "1":
                self.depositUI()
            elif choice == "2":
                self.withdrawUI()
            elif choice == "3":
                self.showBalanceUI()
            elif choice == "4":
                self.showTransactionsUI()
            elif choice == "5":
                self._animate_process("Ejecting card")
                print(" Thank you for banking with City National ATM.")
                print(" Goodbye!\n")
                break
            else:
                print("\n [!] Invalid option. Choose 1 to 5.\n")


def login():
    WIDTH = 56
    print("\n" + "=" * WIDTH)
    print(f"{'🏦  CITY NATIONAL ATM':^{WIDTH}}")
    print(f"{'ACCOUNT AUTHENTICATION':^{WIDTH}}")
    print("=" * WIDTH)

    for attempt in range(1, 4):
        account_number = input("\n Enter 8-digit Account Number (or EXIT): ").strip()

        if account_number.upper() == "EXIT":
            return "EXIT"

        if account_number not in accounts:
            print("\n [!] Invalid Account number.")
            print(f" Attempts remaining: {3 - attempt}")
            continue

        account = accounts[account_number]
        entered_pin = pwinput.pwinput(" Enter your 4-digit PIN: ",mask="*").strip()

        if account.verify_pin(entered_pin):
            print("\n Account verified successfully.")
            time.sleep(0.5)
            return account
        else:
            print("\n [!] Incorrect PIN.")
            print(f" Attempts remaining: {3 - attempt}")

    print("\n [X] Authentication failed. Card session terminated.")
    print(" [X] Please contact your bank.\n")
    return None

def main():
    while True:
        result = login()

        if result == "EXIT":
            print("\n Shutting down ATM terminal. Goodbye!\n")
            break

        if result is None:
            time.sleep(2)
            print(" Resetting ATM terminal for next customer...")
            continue

        atm = UserInterface(result)
        atm.start()
        print("\n Returning to login screen...")


if __name__ == "__main__":
    main()
