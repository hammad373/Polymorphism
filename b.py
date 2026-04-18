class Laptop:
    def __init__(self):
        self.__sprice=900
        self.aprice=650
    def info(self):
        print("Actual Price :",self.aprice)
        print("Selling Price :",self.__sprice)
    def change_price(self,a,s):
        self.aprice=a
        self._sprice=s

o1=Laptop()
o1.info()

o1.aprice=700
o1.__sprice=1000
o1.info()

o1.change_price(1000,1500)
o1.info()