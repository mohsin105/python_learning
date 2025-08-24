def outer():
    print('hello')
    def inner():
        print('world')
        return 300
    return inner()

print(outer())


def bigger(task):
    print("bigger started working")
    task() #the parameter was a function
    print("work ends")


def small_section():
    print("i m small")

bigger(small_section) #function is sent as a argument. 