arr=input()
# print(arr)
cntL=0
cntR=0
cntSub=0
substring=[]
begin=0
for i in range(len(arr)):
    if arr[i]=='L':
        cntL=cntL+1
        # print(i,'L count',cntL)
    elif arr[i]=='R':
        cntR=cntR+1
        # print(i,'R count',cntR)
    if(cntL==cntR):
        # print(cntL,cntR)
        cntSub=cntSub+1
        # for j in range(i+1):
        #     print(arr[j],end="")
        substring.append(arr[begin:i+1])
        # print(substring)
        cntL=0
        cntR=0
        begin=i+1
# for chr in substring:
#     print(chr)
# print('\n')
print(cntSub)
for chr in substring:
    print(chr)