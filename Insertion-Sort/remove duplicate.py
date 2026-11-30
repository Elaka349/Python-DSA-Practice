arr=[4,2,4,1,2]
for i in range(1,len(arr)):
    key=arr[i]
    j=i-1
    while j>=0 and arr[j]>key:
        arr[j+1]=arr[j]
        j=j-1
    arr[j+1]=key
result=[]
for i in range(len(arr)):
    if arr[i] not in result:
        result.append(arr[i])
print(result)
