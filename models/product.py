class Product:

    def __init__(self, new_name, new_price, new_description, new_stock):
        self.set_name(new_name)
        self.set_price(new_price)
        self.description = new_description
        self.set_stock(new_stock)
        
    def get_name(self):
        return self._name
    
    def set_name(self, new_name):
        if new_name != "":
            self._name = new_name
        else:
            print("The product name cannot be empty")            
        
    def get_price(self):
        return self._price
            
    def set_price(self, new_price):
        if new_price > 0:
            self._price = new_price
        else:
            print("The price must be greater than 0")  
            
    def get_stock(self):
        return self._stock
            
    def set_stock(self, new_stock):
        if new_stock >= 0:
            self._stock = new_stock
        else:
            print("The stock cannot be negative")       