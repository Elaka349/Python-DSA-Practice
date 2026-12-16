class Solution:
    def ZeroRight(self,arr):
        arr.sort()
        left=0
        for right in range(len(arr)):
            if arr[right]!=0:
                arr[left],arr[right]=arr[right],arr[left]
                left+=1
        return arr
arr=[1,0,8,0,2,4,0]
obj=Solution()
print(obj.ZeroRight(arr))