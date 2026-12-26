import pandas as pd
def formatting(position):
    print("=" * 30)
    print(f"| Showing {position} |")
    print("=" * 30)

class Banking:
    #self variable or global variables
    email=None
    name=None
    password=None
    phone=None
    amount=0.0
    deposits_history=[]
    withdrawal_history=[]
    def excel_file_handling(self):
        df = pd.DataFrame({
            "Name":self.name,
            "Email":self.email,
            "Phone":self.phone,
            "Amount":self.amount,
            "Password":self.password,
            "Deposits":self.deposits_history,
            "Withdrawal":self.withdrawal_history,
        })
        df.to_excel("Banking.xlsx")
        print("Banking Data Saved Successfully to Excel File")

    def show_user_details(self):
        formatting("User Details")
        print("Email:",self.email)
        print("Name:",self.name)
        print("Phone:",self.phone)
        print("Amount:",self.amount)
        star = "*"*len(self.password)
        print("Password:",star)
        # print("Password:",self.password)

    def deposits(self):
        formatting("Deposits")
        amount = float(input("Enter your Amount : "))
        if amount > 0:
            self.amount+=amount
            self.deposits_history.append(amount)
            print(f"Deposit of Rs.{amount} Successfully")
        else:
            print("Amount can't be negative or 0")


    def withdrawal(self):
        formatting("Withdrawal")
        amount = float(input("Enter your Amount : "))
        if 0 < amount <= self.amount:
            self.amount-=amount
            self.withdrawal_history.append(amount)
            print(f"Withdrawal of Rs.{amount} Successfully")
        else:
            print("Amount can't be negative or 0")

    def min_deposits(self):
        amount = float(input("Enter your Amount (Min 1000): "))
        if amount >= 1000:
            self.amount = amount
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
    bank.amount = 12000
    bank.phone = "+91 70596 63127"
    bank.withdrawal_history.extend([1200,110,120])
    bank.deposits_history.extend([200,112,1100])
    bank.show_user_details()
    bank.excel_file_handling()