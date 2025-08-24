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