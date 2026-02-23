class BankAccount:
    def __init__(self,acc_holder,balance):
        if not isinstance(acc_holder, str):
            raise TypeError("Your account holder name and balance should be a string")
        if not isinstance(balance, (int,float)):
            raise TypeError("Balance should be a integer or float")
        if balance < 0:
            raise ValueError("Balance should be a positive number")
        self.__acc_holder= acc_holder
        self.__balance= balance
    
    @property
    def acc_holder(self):
        return self.__acc_holder
    
    @property
    def balance(self):
        return self.__balance
    
    @balance.setter
    def balance(self, new_balance):
        if new_balance < 0:
            raise ValueError("Balance must be positive")
        self.__balance= new_balance
        
    def deposit(self, amount):
            if amount <= 0:
                raise ValueError("Deposit amount must be greater than zero")
            
            self.__balance+=amount
            
    def withdraw(self,amount):
            if amount <0:
                raise ValueError("Withdrawal amount cannot be negative")
            
            if amount> self.__balance:
                raise ValueError("Amount cannot exceed the balance")
            
            self.__balance-= amount
            
        

account = BankAccount("Thiyane Xavier", 1950)

account.deposit(450)
account.withdraw(300)

print("Your balance is: RM", account.balance)

        
    