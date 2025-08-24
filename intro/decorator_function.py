def logtime(func):
    def wrapper():
        print("Before: ")
        val=func()
        print("after")
        return val
    
    return wrapper #() wrapper k call korle problem


@logtime
def hello():
    print("hello")


hello()