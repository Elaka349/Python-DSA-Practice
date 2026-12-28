class solution:
    def searchRange(self,arr,target):
        first=self.findFirst(arr,target)
        last=self.findLast(arr,target)
        return [first,last]
    def findFirst(self,arr,target):
        left=0
        right=len(arr)-1
        result=-1
        while left<=right:
            mid=(left+right)//2
            if arr[mid]==target:
                result=mid
                right=mid-1
            elif arr[mid]<target:
                left=mid+1
            else:
                right=mid-1
        return result
    def findLast(self,arr,target):
        left=0
        right=len(arr)-1
        result=-1
        while left<=right:
            mid=(left+right)//2
            if arr[mid]==target:
                result=mid
                left=mid+1
            elif arr[mid]<target:
                left=mid+1
            else:
                right=mid-1
        return result
obj=solution()
print(obj.searchRange([1,1,2,2,3,4,5,5,6,7,8],5))
print(obj.searchRange([1,2,3,4,5,6,6,6,7,8],9))




        

