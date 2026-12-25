class Solution:
    def findmin(self,arr):
        left=0
        right=len(arr)-1
        while left<right:
            mid=(left+right)//2
            if arr[mid]>arr[right]:
                left=mid+1
            else:
                right=mid
        return arr[left]
obj=Solution()
print(obj.findmin([5,6,7,1,2,3,4]))