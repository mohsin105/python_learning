from main import User,Customer,Admin,Employee,Order,Restaurent,Menu,FoodItem


mamar_hotel=Restaurent('mamar hotel')

#Customer Interface
def customer_menu():
    name=input("Enter your name: ")
    phone=int(input("Enter you phone number: "))
    email=input("Enter your email: ")
    address=input("Enter your address: ")

    customer=Customer(name,phone,email,address)

    print("Welcome",customer.name)
    while True:
        print ("""Options:
            1. View Menu
            2. Add item to Cart
            3. View Cart
            4. Pay Bill
            5. Exit""")
        choice=int(input("Enter your choice: "))
        if choice==1:
            customer.view_menu(mamar_hotel)
        elif choice==2:
            item_name=input("Enter Item Name: ")
            quantity=int(input("Enter quantity: "))
            customer.add_to_cart(mamar_hotel,item_name,quantity)
        elif choice==3:
            customer.view_cart()
        elif choice==4:
            customer.pay_bill()
        elif choice==5:
            break
        else:
            print("Invalid choice")


def admin_menu():
    name=input("Enter your name: ")
    phone=int(input("Enter you phone number: "))
    email=input("Enter your email: ")
    address=input("Enter your address: ")

    admin=Admin(name,phone,email,address)

    print("*****Welcome*****",admin.name)
    while True:
        print("""****Admin Options:
              1. Add New Item
              2. Add New Employee
              3. View Employee
              4. View Items
              5. Delete Item
              6.Exit""")
        choice=int(input("Enter Your Choice: "))
        if choice==1:
            item_name=input("Enter Item Name: ")
            price=int(input("Enter Item Price: "))
            quantity=int(input("Enter Item Quantity: "))
            item=FoodItem(item_name,price,quantity)
            admin.add_new_item(mamar_hotel,item)
        elif choice==2:
            name=input("Enter Employee name: ")
            phone=int(input("Enter Employee phone number: "))
            email=input("Enter Employee email: ")
            address=input("Enter Employee address: ")
            age=int(input("Enter Employee Age: "))
            designation=input("Enter employee designation: ")
            salary=int(input("Enter salary: "))
            employee=Employee(name,phone,email,address,age,designation,salary)
            admin.add_new_employee(mamar_hotel,employee)
        elif choice==3:
            admin.view_employee(mamar_hotel)

        elif choice==4:
            admin.view_item(mamar_hotel)
        elif choice==5:
            item_name=input("Enter Item name to remove: ")
            
            admin.delete_item(mamar_hotel,item_name)
        elif choice==6:
            break
        else:
            print("Invalid Index")


while True:
    print("*****Welcome*****")
    print("""
          1.Customer
          2.Admin
          3.Exit""")
    choice=int(input("Enter Your Choice: "))
    if choice==1:
        customer_menu()
    elif choice==2:
        admin_menu()
    elif choice ==3:
        break
    else:
        print("Invalid Index")