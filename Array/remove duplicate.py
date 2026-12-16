class Solution:
    def removeDuplicate(self,arr):
        if len(arr)==0:
            return 0
        arr.sort()
        left=0
        for right in range(1,len(arr)):
            if arr[left]!=arr[right]:
                left+=1
                arr[left]=arr[right]
        return left + 1
arr=[1,2,3,2,4,5,6,1]
obj=Solution()
print(obj.removeDuplicate(arr))
