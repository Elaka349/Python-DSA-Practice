class Solution:
    def peak(self,arr):
        left=0
        right=len(arr)-1
        while left<right:
            mid=(left+right)//2
            if arr[left]<arr[mid]:
                left=mid+1
            else:
                right=mid
        return left
obj=Solution()
print(obj.peak([1,2,3,4]))