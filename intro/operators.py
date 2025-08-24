print("OR Operator: ")
# if first operand is false then second operand is selected. 
# if first operand is true then first operand is selected
print( 0 or 1) # 1
print( False or "hey") #hey
print("hi" or "hey") #hi
print([] or False) # False because empty bracket is considered false
print([] or True) #True
print(False or []) # [] because first operand is false so, second one is selected. even though that too is false





print("AND Operator: ")
# AND operator ONLY evaluates the second operand /argument WHEN 
# the first operand is true. 
# if first operand is false, the operation stops then and there. 
print( 0 and 1) # 0
print( False and "hey") #false
print("hi" and "hey") #hey
print([] and False) # False because empty bracket is considered false
print([] and True) #[]
print(False and []) #false