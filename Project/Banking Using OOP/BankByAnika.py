class Bank:
    deposits=0
    email=""
    name=""
    password = ""
    phone=""
    amount=0
    choices=""
    def login(self):
        self.email=str(input("Enter your email:").lower())
        self.name=input("Enter your name:").lower()
        self.password=input("Enter your password:")
        self.phone=int(input("Enter your phone number:"))
        return "Registered Successfully"
    def registration(self):
        email=str(input("Enter your email:").lower())
        password=str(input("Enter your password:"))
        if self.email == email and self.password == password:
            return "Registration Successful"
        else:
            return False
            # return "Wrong Registration Details"
    def choice(self):
        choices=int(input("Enter 0 for Deposit or 1 for Withdraw"))
        if choices ==0:
            return "Welcome to Deposit Section"
        elif choices==1:
            return "Welcome to Withdraw Section"
        else:
            return False
    def deposit(self):
        amount=int(input("Enter your amount:"))
        if amount>=10:
            self.deposits+=amount
            return f"Deposited {amount} Successfully"
        else:
            return "Deposit Amount is too less"
    def withdraw(self):
        amount=int(input("Enter your amount:"))
        if amount>=10:
            self.deposits-=amount
            return f"Withdrawn {amount} Successfully"
        else:
            return "Withdraw Amount is too less"

log= Bank()
print(log.login())
reg=Bank()
if reg.registration()==False:
    print("Registration Failed")
    reg.registration()
else:
    print(reg.registration())
cho=Bank()
if cho.choice()==False:
    print("You are in the Withdraw Section")
    cho.withdraw()
else:
    print("You are in the Deposit Section")
    cho.deposit()
dep=Bank()
print(dep.deposit())
wit=Bank()
print(wit.withdraw())


