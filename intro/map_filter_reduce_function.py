from functools import reduce
li1=[2,5,11]

# full method
def double(a):
    return a*2

# lambda function
doublel=lambda a:a*2

# newlist=map(double,li1)
newlist=map(doublel,li1)

# lambda function directly inside the map function 
newlist2=map(lambda a:a*2,li1)


print(list(newlist))




# Filter Function -------------------------------> 


lifilter=[1,2,3,4,5,6,7,8,9,10]

def onlyEven(a):
    if a%2==0:
        return True
    else:
        return False
    # shortcut-> 
    # return a%2==0



onlyEvenLamb=lambda a: a%2==0


# evenList=filter(onlyEven,lifilter)

evenList=filter(onlyEvenLamb,lifilter)

evenList2=filter(lambda a:a%2==0,lifilter)

print(list(evenList2))






# Reduce Function ------------------------> 
expenses=[
    ('Dinner', 80),
    ('Car Repair', 120),
    ('grocery', 60)
]

sum=0

for ex in expenses:
    sum=sum+ex[1]

sum2= reduce(lambda a,b: a[1]+b[1],expenses)
print(sum)