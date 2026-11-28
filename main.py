import time
from datetime import datetime


accounts = {
    "12345678": BankAccount("12345678", "Amila", 25000, "1234"),
    "87654321": BankAccount("87654321", "Kamal", 50000, "5678"),
    "11223344": BankAccount("11223344", "Nimal", 75000, "9876"),
    "55667788": BankAccount("55667788", "Saman", 100000, "2468")
}
class BankAccount:
    def __init__(self,account_number,name,balance=0,pin="1234"):
        self.account_number = account_number
        self.name = name
        self.balance = balance
        self.pin = pin
        self.transactions =[]
        self._txn_counter = 1000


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
        else:
            self.balance-=amount
            record = self._record_transaction("WITHDRAWAL", amount)
            return True, "Withdrawal successful.", record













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
        entered_pin = input(" Enter your 4-digit PIN: ").strip()

        if account.verify_pin(entered_pin):
            print("\n [OK] Account verified successfully.")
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