import sys
list1=["hello" , 5 , "dekhi" , "name" , 7.44, "m"]

# list1.extend(["joshim",6, "computer"])
list1+=["joshim",6, "computer"]
print(list1)
list1.append("intel")
print(list1)

#BUT
list1.extend("amd") #each character of the string would a separate element of the list1 list. 
print(list1)


# Removing a specific Element
list1.remove("dekhi")
print(list1)

# return and remove the last element of the List
print(list1.pop())
print(list1)



# To copy a list ------> 
# list2=list1[:]


lsit5=[2,5,"sdg","pkl"]

tuple2=(2,5,"sdg","pkl")

print(sys.getsizeof(lsit5), "bytes")
print(sys.getsizeof(tuple2), "bytes")

