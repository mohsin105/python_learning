x=10
print(type(x))
print(x)
print(x+5)


m='mohsin'
i="ibn"
print(m+i) #no space between variables 
print(m+' '+i)
print(m+' '+i+' aftab')
print(m,i) #automatic space between variables
print(m,i,'aftab')


print(type(i))
mi=f"{m}{i}"
mi2=f"{m} {i}"
print(mi)
print(mi2)
# + sign diye different data type er variable concatanate kora jay na, error
# print(m+' '+i+x)
print(m,i,'aftab',x) #can print different data type variable together. 
# print('#')
print('favourite number is',x) # using + sign instead of , will give error

#typecasting
f=10.2345
print(f)
print(type(f))
f=int(f)
print(f)
print(type(f))
















#list (array equivalent in python )


li=[19,45,35,68,54,32,56,98,15,34,75]
# print(li) #prints the entire list
print(li[::-1])
for i,num in enumerate(li):
    print(i,num)
for num in li:
    if num%5==0:
        print(num)