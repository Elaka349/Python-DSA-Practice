class Solution:
    def find(self,arr,target):
        left=0
        right=len(arr)-1
        result=-1
        while left<=right:
            mid=(left+right)//2
            if arr[mid]>=target:
                result=arr[mid]
                right=-1
        return result
obj=Solution()
print(obj.find([2,4,6,8,10],5))
