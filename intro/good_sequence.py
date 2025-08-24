n=int(input())
arr=list(map(int,input().split()))
# print(arr)

cnt={}
# print(type(cnt))
for i in range(len(arr)):
    cnt[arr[i]]=arr.count(arr[i])
total_step=0

for key,value in cnt.items():
    # print(key,value)
    if value!=key and value>key//2:
        # print("hello world")
        # print(abs(value-key))
        total_step=total_step+abs(value-key)
        # print(total_step)
    elif value<=key//2:  
        # print("jello world")
        total_step=total_step+value
    # print(key-value)
print(total_step)
    # total_step=total_step+max(key)