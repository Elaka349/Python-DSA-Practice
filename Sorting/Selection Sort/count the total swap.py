arr=[5,3,2,1]
count=0
for i in range(len(arr)-1):
    min_index=i
    for j in range(i+1,len(arr)):
        if arr[j]<arr[min_index]:
            min_index=j
    if min_index!=i:
        arr[i],arr[min_index]=arr[min_index],arr[i]
    count+=1
print(arr)
print("pass =",count)