from restaurent import FoodItem
class Order:
    def __init__(self):
        self.items={} #dictionary of ordered items
                    #{item object:quanity}
    
    def add_item(self,item):
        if item in self.items:
            self.items[item]+=item.quantity
        else:
            self.items[item]=item.quantity
            
    def remove(self,item):
        if item in self.items:
            del self.items[item]

    def total_price(self):
        sum=0
        for key,value in self.items.items():
            sum=sum+(key.price*value)
        return sum
    def clear(self):
        self.items={}