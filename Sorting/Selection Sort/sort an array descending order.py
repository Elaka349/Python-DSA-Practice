arr=[4,8,2,9,1]
for i in range(len(arr)-1):
    max_index=i
    for j in range(i+1,len(arr)):
        if arr[j]>arr[max_index]:
            max_index=j
    arr[i],arr[max_index]=arr[max_index],arr[i]
print("Descending order:",arr)
