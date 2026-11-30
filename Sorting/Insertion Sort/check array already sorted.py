arr=[1,2,3,4,5]
sorted_array=True
for i in range(1,len(arr)):
    if arr[i]<arr[i-1]:
        sorted_array=False
        break
if sorted_array:
    print("Already Sorted")
else:
    print("Not Sorted")
