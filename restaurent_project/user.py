from order import Order
from restaurent import Restaurent,FoodItem
class User:
    def __init__(self,name,phone,email,address):
        self.name=name
        self.phone=phone
        self.email=email
        self.address=address

class Customer(User):
    def __init__(self, name, phone, email, address):
        self.cart=Order()   #Order() class er object thakbe
        super().__init__(name, phone, email, address)
    
    def view_menu(self,restaurent):
        #restaurent object ti receive korbe
        #ei restaurent er menu te giye
        #oi menu object er show_menu() call korbe
        restaurent.menu.show_menu()
    
    def add_to_cart(self,restaurent,item_name,quantity):
        #check if the item is available on restaurent's menu
        #find_item() ekta object return kore(jodi find korte pare arki)

        #ei returned object ti notun item object e copy kore rakhi. 
        item=restaurent.menu.find_item(item_name)
        if item:
            if quantity<item.quantity:
                item.quantity=quantity
                self.cart.add_item(item)
        else: #jodi kono object return na hoy. 
            #meaning, find_item() kisu return kore ni. 
            print(f'{item_name} is not available')
        
    def view_cart(self):
        print("*****View Cart******")
        print("Name\tPrice\t Quantity")
        for key,value in self.cart.items.items():
            print(key.name,'\t',key.price,'\t',value)
        print(f'Total price: {self.cart.total_price()}')
    
    def pay_bill(self):
        print("Bill paid successfully.")
        self.cart.clear()


class Admin(User):
    def __init__(self, name, phone, email, address):
        super().__init__(name, phone, email, address)
    
    def add_new_item(self,restaurent,item):
        restaurent.menu.add_menu_item(item)        

    def add_new_employee(self,restaurent,employee):
        restaurent.add_new_employee(employee)

    def view_employee(self,restaurent):
        restaurent.view_employee()

    def view_item(self,restaurent):
        #item er list ase restaurent object er
        #menu object er vitore
        restaurent.menu.show_menu()

    def delete_item(self,restaurent,item):
        restaurent.menu.remove_item(item)


class Employee(User):
    def __init__(self, name, phone, email, address,age,designation,salary):
        self.age=age
        self.designation=designation
        self.salary=salary
        super().__init__(name, phone, email, address)

