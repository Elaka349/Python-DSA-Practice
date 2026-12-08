arr=[10,70,90,40,60]
k=2
arr.sort()
if k<=len(arr) and k>0:
    print("Kth smallest element:",arr[k-1])
else:
    print("Invalid K")