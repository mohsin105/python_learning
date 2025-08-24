from user import Admin,Customer,Employee
from order import Order
class Restaurent:
    def __init__(self,name):
        self.name=name
        self.employees=[] #employee object der list
        self.menu=Menu() #Menu object ashbe

    def add_new_employee(self,employee):
        self.employees.append(employee)
    
    def view_employee(self):
        print("Employee List: ")
        for emp in self.employees:
            print(f'{emp.name},{emp.designation}')

class Menu:
    def __init__(self):
        self.items=[] #list of item objects
    
    def add_menu_item(self,item): #used by admin class
        self.items.append(item)

    def find_item(self,item_name):
        for item in self.items:
            if item_name.lower()==item.name.lower():
                return item
        return None

    def remove_item(self,item_name):
        item=self.find_item(item_name)
        if item:
            self.items.remove(item)
        else:
            print("item is not even in the menu")

    def show_menu(self): #used by admin class and customer class
        print("****Menu*******")
        print("Item\tPrice\tQuantity")
        for item in self.items:
            print(f'{item.name}\t{item.price}\{item.quantity}')


class FoodItem:
    def __init__(self,name,price,quantity):
        self.name=name
        self.price=price
        self.quantity=quantity