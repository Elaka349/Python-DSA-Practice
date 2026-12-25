class solution:
    def find(self,arr,target):
        left=0
        right=len(arr)-1
        result=-1
        while left<=right:
            mid=(left+right)//2
            if arr[mid]>=target:
                result=arr[mid]
                right=mid-1
            else:
                left=mid+1
        return result
obj=solution()
print(obj.find([1,3,5,7,8,9],4))