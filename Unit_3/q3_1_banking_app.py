# Name: Abhay Kumar Sahu | ERP No: RU-25-10035 | Unit: 3 | Question: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, acc_no, name, bal=0.0):
        if not self.is_valid_acc(acc_no):
            raise ValueError("Account number must be 6 digits.")
        self._acc_no = acc_no
        self.name = name
        self.__balance = bal
        self.history = [f"Opened with {bal}"]
        BankAccount.total_accounts += 1

    @staticmethod
    def is_valid_acc(acc_no):
        return len(acc_no) == 6 and acc_no.isdigit()

    @classmethod
    def update_rate(cls, rate):
        cls.interest_rate = rate

    def get_balance(self):
        return self.__balance

    def deposit(self, amt):
        if amt <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amt
        self.history.append(f"+{amt} | Bal: {self.__balance}")

    def withdraw(self, amt):
        if amt <= 0 or amt > self.__balance:
            raise ValueError("Invalid amount or insufficient funds.")
        self.__balance -= amt
        self.history.append(f"-{amt} | Bal: {self.__balance}")

    def transfer(self, target, amt):
        self.withdraw(amt)
        target.deposit(amt)
        self.history.append(f"Transferred {amt} to {target._acc_no}")

accts = {}
while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Details 6.Set Rate 7.Exit")
    ch = input("Choice: ")
    try:
        if ch == "1":
            no = input("6-digit Acc No: ")
            nm = input("Name: ")
            bl = float(input("Initial Balance: "))
            accts[no] = BankAccount(no, nm, bl)
            print("Created. Total accounts:", BankAccount.total_accounts)
        elif ch == "2":
            accts[input("Acc No: ")].deposit(float(input("Amount: ")))
        elif ch == "3":
            accts[input("Acc No: ")].withdraw(float(input("Amount: ")))
        elif ch == "4":
            s = input("From Acc: ")
            d = input("To Acc: ")
            accts[s].transfer(accts[d], float(input("Amount: ")))
        elif ch == "5":
            a = accts[input("Acc No: ")]
            print(f"{a.name} | Bal: {a.get_balance()} | Rate: {BankAccount.interest_rate}")
            print("History:", a.history)
        elif ch == "6":
            BankAccount.update_rate(float(input("New rate: ")))
        elif ch == "7":
            break
    except Exception as e:
        print("Error:", e)