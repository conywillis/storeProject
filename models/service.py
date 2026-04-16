class Service:

    def __init__(self, new_name, new_price, new_description, new_duration):
        self.set_name(new_name)
        self.set_price(new_price)
        self.description = new_description
        self.set_duration(new_duration)
        
    def get_name(self):
        return self._name
    
    def set_name(self, new_name):
        if new_name != "":
            self._name = new_name
        else:
            print("The service name cannot be empty")            
        
    def get_price(self):
        return self._price
            
    def set_price(self, new_price):
        if new_price > 0:
            self._price = new_price
        else:
            print("The price must be greater than 0")  
            
    def get_duration(self):
        return self._duration
            
    def set_duration(self, new_duration):
        if new_duration > 0:
            self._duration = new_duration
        else:
            print("The duration must be greater than 0")  