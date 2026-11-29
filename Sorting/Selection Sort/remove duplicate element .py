arr=[4,2,1,2,3]
for i in range (len(arr)-1):
    min_index=i
    for j in range(i+1,len(arr)):
        if arr[j]>arr[min_index]:
            min_index=j
    arr[i],arr[min_index]=arr[min_index],arr[i]
new_arr=[]
for i in range(len(arr)):
    if arr[i] not in new_arr:
        new_arr.append(arr[i])
print(new_arr)