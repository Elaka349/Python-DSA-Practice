arr=[1,6,3,4,5]
flag=True
for i in range(len(arr)-1):
    if arr[i]>arr[i+1]:
        flag=False
        break
if flag:
    print("Array is already sorted")
else:
    print("Array is not sorted")
