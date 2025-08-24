a=20
b=30
print(a)
print(a+b)
print(a,b) #auto space is given by comma separation
print('number a is:',a,'number b is:',b)
# print('number a is:'+a,'number b is:'+b)  
#different data type can not be printed using + method
s1='mohsin' #to declare string, either '' or "" is needed
s2='ibn'
print(s1)
print(s1+s2) #no space is given using + method
print(s1,s2)
s3=f'{s1} {s2}' #using f-string. whatever inside'' will be printed. 
print(s3)
print(f'{s1} {s2}') #f-string can be directly initialised inside print()
s4=f'first name: {s1}, last name: {s2}'
print(s4)






#List in Python ---------> 



list1=[10,45,65,35,48,98,15,6,35,8]  #list type=> [] 3rd bracket or square bracket
# list2={45,35,87,95,215,65,15,87}       #set type => {} 2nd bracket or curly brakcet
# list3=(45,67,81,35,98,15,65)        #tuple type=> () 1st bracket or parentheses
print(list1)
# print(type(list1))
# print('set type does not allow any duplicate',list2)
# print(type(list2))
# print(list3)
# print(type(list3))
# print(list1[::2])
# print('printing the list is reverse',list1[::-1])
# list4=[45,78,35]
# list5=[58,68,65]
# print(list4+list5) #concatanating 2 lists into one list
# list6=list4+list5
# print(list6)


# for num in list1:
#     if num%2 is not 1:
#         print(num)

# print(len(list1))
# for i in range(8,2,-1):
#     print(i)


for i in range(len(list1)):
    list1[i]=list1[i]*2 #list1 itself is updated

print(list1)







#Dictionary ---->


dict1={'first':'mohsin','middle':'ibn','last':'aftab','address':'sylhet','desh':'bdesh','age':10}
# print(dict1)
print(type(dict1))
print(dict1['desh'])
dict1['desh']='bangladesh'
print(dict1)
dict1['face']='shemla'
print(dict1)
print(dict1.values()) #to show all the values in a list
print(dict1.keys()) #to show all the keys in a list
list_person=dict1.values()

print(list_person)
# for key,value in dict1.items():
#     print(key,value)