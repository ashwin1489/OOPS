class product:
    count = 0
    def __init__(self,name,price):
        self.name = name
        self.price = price
        product.count += 1
        
    def get_info(self):
        print(f"price of {self.name} is Rs {self.price}")
        
    @classmethod        
    def total_products(cls):
        print(f"Total number of products {cls.count}")
        
        
    @staticmethod
    def calc_discount(price,discount):
        print(f"discounted  price = {price-(price*discount/100)}")
        
        
p1 = product("Shoes",10000)
p2 = product("Wins",2000)
p3 = product("nones",30000)

# p1.get_info()   
product.total_products()         
p1.calc_discount(p1.price,12)
        