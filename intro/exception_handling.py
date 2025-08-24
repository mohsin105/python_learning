# result=2/0 
# #running this above line, without any try..except block and 
# error handling will cause program to crash


#proper way------------>

try:
    result=2/0
except ZeroDivisionError:
    print("Cannot divide by zero")
finally:
    result=-1


print("Hello Omuk!")
print(result)


try:
    raise Exception("An intentional error")
except Exception as e:
    print(e)
