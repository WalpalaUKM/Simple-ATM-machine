import time
from datetime import datetime

class BankAccount:
    def __init__(self,name,balance=0,pin="1234"):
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