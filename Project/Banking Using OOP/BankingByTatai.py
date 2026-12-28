import pandas as pd
import sqlite3 as sql
import querrys as qr
def formatting(position):
    print("=" * 30)
    print(f"| Showing {position} |")
    print("=" * 30)
class SQLite:
    def __init__(self,name,email,phone,amount,password,deposits,withdrawal):
        self.name = name
        self.email = email
        self.phone = phone
        self.balance = amount
        self.password = password
        self.deposits = deposits
        self.withdrawal = withdrawal

    def sqlite_db_connect(self):
        connection = sql.connect("Banking.db")
        print("Connected to DB Successfully")
        cursor = connection.cursor()
        return connection, cursor
    def sqlite_table_create(self):
        connection, cursor = self.sqlite_db_connect()
        cursor.execute(qr.user_table_create)
        connection.commit()
        print("Table Created Successfully")
    def sqlite_table_insert(self):
        connection, cursor = self.sqlite_db_connect()
        cursor.execute(qr.insert_user_table_data,(self.name,self.email,self.phone,self.balance,self.password))
        connection.commit()
        print("Table Inserted Successfully")
        connection.close()

class Banking:
    #self variable or global variables
    email=None
    name=None
    password=None
    phone=None
    balance=0.0
    deposits_history=[]
    withdrawal_history=[]
    balance_history=[]
    dataFrame = None
    def excel_file_handling(self):
        df = pd.DataFrame({
            "Name":self.name,
            "Email":self.email,
            "Phone":self.phone,
            "Amount":self.balance,
            "Password":self.password,
            "Deposits":self.deposits_history,
            "Withdrawal":self.withdrawal_history,
            "Balance":self.balance_history,
        })
        self.dataFrame = df
        df.to_excel("Banking.xlsx")
        print("Banking Data Saved Successfully to Excel File")

    def show_user_details(self):
        formatting("User Details")
        print("Email:",self.email)
        print("Name:",self.name)
        print("Phone:",self.phone)
        print("Amount:",self.balance)
        star = "*"*len(self.password)
        print("Password:",star)
        # print("Password:",self.password)

    def deposits(self):
        formatting("Deposits")
        amount = float(input("Enter your Amount : "))
        if amount > 0:
            self.balance+=amount
            self.deposits_history.append(amount)
            self.withdrawal_history.append(0)
            self.balance_history.append(self.balance)
            print(f"Deposit of Rs.{amount} Successfully")
        else:
            print("Amount can't be negative or 0")


    def withdrawal(self):
        formatting("Withdrawal")
        amount = float(input("Enter your Amount : "))
        if 0 < amount <= self.balance:
            self.balance-=amount
            self.withdrawal_history.append(amount)
            self.deposits_history.append(0)
            self.balance_history.append(self.balance)
            print(f"Withdrawal of Rs.{amount} Successfully")
        else:
            print("Amount can't be negative or 0")

    def min_deposits(self):
        amount = float(input("Enter your Amount (Min 1000): "))
        if amount >= 1000:
            self.balance = amount
        else:
            print("Amount can't be less than 1000")
            Banking.min_deposits(self)

    def register_user(self):
        formatting("User Register")
        email = input("Enter your Email Address: ")
        name = input("Enter your Name: ")
        password = input("Enter your Password: ")
        Banking.min_deposits(self)
        phone = input("Enter your Phone Number: +91 ")
        self.email = email
        self.name = name
        self.password = password
        self.phone = phone
        print("Account Created Successfully")
        self.login()

    def choice(self):
        text = f"""
What you want to do {self.name}?:
1/. Show user details
2/. Withdraw amount
3/. Deposit amount
4/. Logout
0/. Exit
"""
        print(text)
        choice = int(input("Enter your Choice: "))
        if choice == 1:
            self.show_user_details()
        elif choice == 2:
            Banking.withdrawal(self)
        elif choice == 3:
            Banking.deposits(self)
        elif choice == 4:
            print("Logged out Successfully")
            Banking.excel_file_handling(self)
            self.login()
        elif choice == 0:
            print("Thank you for visiting...")
            Banking.excel_file_handling(self)
            exit()
        else :
            print("Invalid operator ",choice)
            self.choice()
        self.choice()

    def login(self):
        formatting("Login")
        email = input("Enter your Email Address: ")
        if self.email == email:
            # print("Email verified")
            password = input("Enter your Password: ")
            if self.password == password:
                # print("Password verified")
                print("Login Successful")
            else:
                print("Password doesn't match")
                self.login()
        else :
            print("Email not verified")
            self.login()
        Banking.choice(self)
    def start(self):
        # Banking.formatting(self, "T5 Banking Menu")
        Banking.register_user(self)


if __name__ == "__main__":
    bank = Banking()
    # bank.start()
    bank.name = "Chittajit Chakraborty"
    bank.email = "chittajit47@gmail.com"
    bank.password = "*"*len("chittajit1234")
    bank.balance = 12000
    bank.phone = "+91 70596 63127"
    bank.withdrawal_history.extend([1200,110,120])
    bank.deposits_history.extend([200,112,1100])
    bank.balance_history.extend([12000,13000,11000])
    bank.show_user_details()
    bank.excel_file_handling()
    sqlite = SQLite(bank.name, bank.email, bank.phone,bank.balance,bank.password,bank.deposits_history,bank.withdrawal_history)
    sqlite.sqlite_table_create()
    sqlite.sqlite_table_insert()