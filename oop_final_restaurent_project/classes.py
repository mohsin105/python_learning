import copy
class Admin:
    def __init__(self,name):
        self.name=name
    
    def add_new_item(self,restaurent,item):
        restaurent.add_item_to_menu(item)
    
    def remove_item(self,restaurent,item_name):
        restaurent.menu.remove_item(item_name)

    def add_new_customer(self,restaurent,name,mail,address):
        customer=Customer(name,mail,address)
        restaurent.customers.append(customer)
        print("Customer added successfully")

    def view_customer(self,restaurent):
        restaurent.show_customer()

    def remove_customer(self,restaurent,customer_name):
        restaurent.remove_customer(customer_name)

    def view_menu(self,restaurent):
        restaurent.menu.show_menu()

    def modify_menu(self,restaurent,item_name,price):
        #update the item's price
        restaurent.menu.modify_menu(item_name,price)
    
class Customer:
    def __init__(self,name,email,address):
        self.name=name
        self.email=email
        self.address=address
        self.balance=0
        self.cart=Order() #order class
        self.history=[] #list of past order objects

    def view_menu(self,restaurent):
        restaurent.show_menu()

    def check_balance(self):
        print("Your balance is",{self.balance})
    
    def place_order(self,restaurent,item_name):
        item=restaurent.menu.find_item(item_name)
        if item:
            if item.price<self.balance:
                self.cart.add_item(item)
                self.balance-=item.price
                print("Order done!!!")
                order_to_store=copy.deepcopy(self.cart)
                self.history.append(order_to_store)
                self.cart.clear()
            else:
                print("Not enough Balance. ")
            
        else:
            print("Item not avaiable")

    def past_orders(self):
        print("-----Your Past Orders------")
        print("Item\tPrice")
        for order in self.history:
            for item in order.items:
                print(f'{item.name}\t{item.price}')
    
    def add_balance(self,amount):
        self.balance+=amount
        print("Balance Updated!!!")
        print(f'Your current balance is {self.balance}')



class Restaurent:
    def __init__(self,name):
        self.name=name
        self.customers=[] #list of customer objects
        self.menu=Menu() #list of item objects
        
    def add_item_to_menu(self,item):
        self.menu.add_menu_item(item)

    def remove_item(self,item_name):
        self.menu.remove_item(item_name)

    def show_customer(self):
        print("***Customer List:****")
        print("Name\tEmail\tAddress")
        for person in self.customers:
            print(f'{person.name}\t{person.email}\t{person.address}')
            
    def remove_customer(self,customer_name):
        for person in self.customers:
            if customer_name.lower()==person.name.lower():
                self.customers.remove(person)
                print("Customer removed successfully")
            

    def show_customer_details(self,customer_name):
        for person in self.customers:
            if person.name.lower()==customer_name.lower():
                print("Name\tEmail\tAddress")
                print(f'{person.name}\t{person.email}\t{person.address}')
    
    def show_menu(self):
        self.menu.show_menu()

    def modify_menu(self,item_name,price):
        self.menu.modify_menu(item_name,price)


class Menu:
    def __init__(self):
        self.items=[] #list of FoodItem Objects

    def add_menu_item(self,item):
        self.items.append(item)
        print("Item is added to Menu!!!")
    
    def find_item(self,item_name):
        for item in self.items:
            if item_name.lower()==item.name.lower():
                return item
        return None
    
    def remove_item(self,item_name):
        item=self.find_item(item_name)
        if item:
            self.items.remove(item)
            print("Item Removed!!!!")
        else:
            print("Item is not in the list")
    
    def show_menu(self):
        print("****Restaurent Menu******")
        print("Name\tPrice")
        for item in self.items:
            print(f"{item.name}\t{item.price}")
    
    def modify_menu(self,item_name,price):
        item=self.find_item(item_name)
        if item:
            item.price=price
            print("Price is Updated!!")
        else:
            print("Item Not Avaiable!!")


class FoodItem:
    def __init__(self,name,price):
        self.name=name
        self.price=price

class Order:
    def __init__(self):
        self.items=[] #list of ordered item objects
    
    def add_item(self,item):
        self.items.append(item)
    
    def remove_item(self,item):
        pass
    def clear(self):
        self.items=[]

