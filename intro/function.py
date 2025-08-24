# def all_num(*numbers):
#     print(numbers)
#     for num in numbers:
#         print(num)

# all_num(54,65,35,48,698,14,65,57,32,98)

def more_num(num1, num2, *numbers):
    print(numbers)#first two arguments will be passed to num1, num2. then
    # rest of the arguments will be stored in *numbers as a tuple

more_num(75,98,6583,15,86,78,95)

# def name_test(one,two):
#     formal=one+' '+two
#     formal2=f'{one} {two}'
#     print(formal)
#     print(formal2)

# name_test('mohsin','ibn')
# name_test(two='ibn',one='mohsin')

def full_name(first,second,**rest):
    print(rest)
    rest.values()
    print(first,second,end=" ")
    for key,value in rest.items():
        print(value,end=" ")


full_name(first='mohsin',second='aftab',rest='ibn',rest2='foga',title2='fogir jamai',age=30)