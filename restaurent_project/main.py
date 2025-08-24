# from user import User,Customer,Admin,Employee
# from restaurent import Restaurent,Menu,FoodItem
# from order import Order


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
            else:
                print("this much amount of food is not available")
        else: #jodi kono object return na hoy. 
            #meaning, find_item() kisu return kore ni. 
            print(f'{item_name} is not available')
        
    def view_cart(self):
        print("*****View Your Cart******")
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
            print(f'{item.name}\t{item.price}\t{item.quantity}')




class FoodItem:
    def __init__(self,name,price,quantity):
        self.name=name
        self.price=price
        self.quantity=quantity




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


#creating admin and restaurent
# admin=Admin('mama',6546,'mama@gmail.com','sylhet')
# mamar_hotel=Restaurent('mamar hotel')

# creating food items and adding them to menu
# pizza=FoodItem('pizza',12,20)
# burger=FoodItem('burger',10,30)
# piaju=FoodItem('piaju',2,100)
# admin.view_item(mamar_hotel)
# admin.add_new_item(mamar_hotel,pizza)
# admin.add_new_item(mamar_hotel,burger)
# admin.add_new_item(mamar_hotel,piaju)

# #creating employees and adding them to employee list
# kabir=Employee('kabir',8764,'kab@gmail.com','dhkaa',21,'staff',15000)
# masud=Employee('masud',654,'ma@gm.com','hofar',32,'manager',25000)
# admin.add_new_employee(mamar_hotel,kabir)
# admin.add_new_employee(mamar_hotel,masud)

# eater=Customer('mony',6876,'mony@gmail.com','barishal')
# admin.view_item(mamar_hotel)
# admin.view_employee(mamar_hotel)
# eater.view_menu(mamar_hotel)
# eater.view_cart()
# eater.add_to_cart(mamar_hotel,'pizza',8)
# eater.add_to_cart(mamar_hotel,'burger',14)
# eater.view_cart()
# eater.pay_bill()
# eater.view_cart()
