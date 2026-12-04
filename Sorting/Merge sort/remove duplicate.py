def merge_sort(arr):
    if len(arr)<=1:
        return arr
    mid=len(arr)//2
    left=merge_sort(arr[:mid])
    right=merge_sort(arr[mid:])
    return merge(left,right)
def merge(left,right):
    result=[]
    i=0
    j=0
    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
arr=[4,2,1,1,7,2,3]
sorted_arr=merge_sort(arr)
result=[]
for i in range(len(sorted_arr)):
    if i==0 or sorted_arr[i]!=sorted_arr[i-1]:
        result.append(sorted_arr[i])
print(result)