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