#__ private attribute
#_protected attribut 

class BankAccout:
    def __init__(self,name,balance):
        self.name = name
        self.__balance = balance
        
    def get_balance(self):
        return self.__balance
    
    def set_balance(self,newBalance):
        self.__balance = newBalance    
        
        
acc1 = BankAccout("Rahul",10000)


acc1.set_balance(2900000)
print(acc1.name,acc1.get_balance())        