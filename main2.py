class Computer:

    def __init__(self):
        self.__maxprice = 900

    def sell(self):
        print("Selling Price: {}".format(self.__maxprice))
    
    def setMaxPrice(self,price):
        self.__maxprice = price

C = Computer()
C.sell()
#change the price
C._maxprice = 1000
C.sell()
#using setter function
C.setMaxPrice(1000)
C.sell()