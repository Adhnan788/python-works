class Bank:
    acc_num:int
    name:str
    acc_type:str
    balance:int

    def bank_acc(self,acc_num,name,acc_type,balance):
        self.acc_num = acc_num
        self.name = name
        self.acc_type = acc_type
        self.balance = balance

    def deposit(self,amount):
        self.balance+=amount

        print(f"your account {self.acc_num} credited with {amount} you avl bal is {self.balance}")

    def withdraw(self,amount):
        if amount<self.balance:
            self.balance-=amount
            print(f"your account {self.acc_num} credited with{amount} you avl bal is {self.balance}")

        else:
            print("transaction failed insuuficent balance")

    def bal_enq(self):
        print(f"hai {self.name}your acc bal is{self.balance}")
            
bank_acc_instance1=Bank()

bank_acc_instance1.bank_acc(1000,"hari","saving",5000)
bank_acc_instance1.deposit(10000)
bank_acc_instance1.withdraw(6000)
