from classes import Admin,Customer,Restaurent,Menu,Order,FoodItem

mamar_hotel=Restaurent('mamar_hotel')
def admin_interface():
    name=input("Enter Admin Name: ")
    admin=Admin(name)
    print("Welcome Admin",admin.name)
    while True:
        print("""------Admin Menu-------
              1. Create Customer
              2. Remove Customer
              3. View All Customer
              4. Manage Restaurent Menu
              5. Back to Home-page""")
        choice=int(input("Enter an Option: "))
        if choice==1:
            name=input("Enter Customer Name: ")
            mail=input("Enter Customer mail: ")
            address=input("Enter Customer Address: ")
            admin.add_new_customer(mamar_hotel,name,mail,address)

        elif choice==2:
            customer_name=input("Enter Customer name to remove: ")
            admin.remove_customer(mamar_hotel,customer_name)

        elif choice==3:
            admin.view_customer(mamar_hotel)

        elif choice==4:
            while True:
                print("Menu Managing Options:")
                print("""
                      1. View Menu
                      2. Add Item to Menu
                      3. Remove Item from Menu
                      4. Update price
                      5. Back to Admin Menu""")
                choice=int(input("Enter your choice: "))
                if choice==1:
                    admin.view_menu(mamar_hotel)
                elif choice==2:
                    item_name=input("Enter Item Name: ")
                    item_price=int(input("Enter Item price: "))
                    item=FoodItem(item_name,item_price)
                    admin.add_new_item(mamar_hotel,item)
                elif choice==3:
                    item_name=input("Enter Item Name to remove: ")
                    admin.remove_item(mamar_hotel,item_name)
                elif choice==4:
                    item_name=input("Enter Item Name: ")
                    price=int(input("Enter New price: "))
                    admin.modify_menu(mamar_hotel,item_name,price)
                elif choice==5:
                    break
                else:
                    print("Invalid Choice!!")
        elif choice==5:
            break
        else:
            print("Invalid Option")


def customer_interface():
    name=input("Enter Customer Username: ")
    #customer er list theke ei name ti match korte hobe. 
    match=0
    for customer in mamar_hotel.customers:
        if customer.name.lower()==name.lower():
            match=1
            while True:
                print(f"-----{customer.name}'s Menu-----")
                print("""
                    1. View Restaurent Menu
                    2. View Balance
                    3. Add Balance
                    4. Place Order
                    5. View Past Order
                    6. Back To Home-page """)
                choice=int(input("Enter and Option: "))
                if choice==1:
                    mamar_hotel.show_menu()
                elif choice==2:
                    customer.check_balance()
                elif choice==3:
                    amount=int(input("Enter amound to add: "))
                    customer.add_balance(amount)
                elif choice==4:
                    item_name=input("Enter Item Name: ")
                    customer.place_order(mamar_hotel,item_name)
                elif choice==5:
                    customer.past_orders()
                elif choice==6:
                    break
                else: 
                    print("Invalid Option")
    if match==0:
        print("This customer is not registered!!")



    

while True:
    print("""---Restaurent Management System-----
          1. Admin Login
          2. Customer Login
          3. Exit""")
    choice=int(input("Select an Option: "))
    if choice==1:
        admin_interface()
    elif choice==2:
        customer_interface()
    elif choice==3:
        break
    else:
        print("Invalid Choice.")

# mamar_hotel.show_menu()