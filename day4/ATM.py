class Atm:
    def __init__(self):
        self.balance=0.0
    
    def deposit(self,amount):
        self.balance+=amount

    def withdraw(self,amount):
        if amount>self.balance:
            print("insufficent balance")
        else:
            self.balance-=amount

ob=Atm()
while True:
    print("1.Withdraw 2.Deposit 3.Balance Enq 4.Exit")
    print("Enter your choice:")
    ch=int(input())
    if ch==1:
        amount=float(input("Enter Amount: "))
        ob.withdraw(amount)
    elif ch==2:
        amount=float(input("Enter Amount: "))
        ob.deposit(amount)
    elif ch==3:
        print("Your balance is: ",ob.balance)
    elif ch==4:
        break 
    else:
        print("Enter Invalid Choice")
