n=int(input())
arr=list(map(int,input().split()))
# arr=[10,20,34,66,60,78]
# print(arr)
cnt=0
# print(type(arr))
while all(x%2==0 for x in arr):
    cnt=cnt+1
    for i in range(len(arr)):
        arr[i]=arr[i]//2
    # print(arr)
print(cnt)
# print(all(x%2==0 for x in arr))

