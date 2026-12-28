class solution:
    def missing(self,arr,k):
        left=0
        right=len(arr)-1
        while left<=right:
            mid=(left+right)//2
            missing=arr[mid]-(mid+1)
            if missing<k:
                left=mid+1
            else:
                right=mid-1
        return left+k
obj=solution()
print(obj.missing([2,4,6,8],4))