arr=[10,50,40,20,30]
k=2
arr.sort(reverse=True)
if k<=len(arr) and k>0:
    print("Kth element=",arr[k-1])
else:
    print("Invalid K")
