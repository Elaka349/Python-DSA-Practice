class solution:
    def search(self,arr,target,left,right):
        if left>right:
            return -1
        mid=(left+right)//2
        if arr[mid]==target:
            return mid
        elif arr[mid]<target:
            return self.search(arr,target,mid+1,right)
        else:
            return self.search(arr,target,left,mid-1)
arr=[10,20,30,40,50]
obj =solution()
print(obj.search(arr, 50, 0, len(arr)-1))



