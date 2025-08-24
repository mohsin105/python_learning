#basic nested function 
def count_nested():
    count=0

    def increment():
        nonlocal count
        count=count+1
        print(count)

    increment()

# count_nested()


# Closures
# The outer function returns the inner function itself

def count_closure():
    count=0

    def increment():
        nonlocal count
        count=count+1
        # print(count)
        return count
    
    return increment

conituousIcrement=count_closure() #the inner function gets assigned to this variable

print(conituousIcrement())
print(conituousIcrement())
print(conituousIcrement())
print(conituousIcrement())
# conituousIcrement()
# conituousIcrement()
# conituousIcrement()
# conituousIcrement()
