class solution:
    def minimum(self,arr):
        left=0
        right=len(arr)-1
        while left<right:
            mid=(left+right)//2
            if arr[mid]<arr[right]:
                right=mid
            else:
                left=mid+1
        return arr[left]
obj=solution()
print(obj.minimum([10,20,30,40,50]))