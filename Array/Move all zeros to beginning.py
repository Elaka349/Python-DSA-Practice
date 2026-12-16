class Solution:
    def MoveBeginning(self,arr):
        arr.sort()
        left=len(arr)-1
        for right in range(len(arr)-1,-1,-1):
            if arr[right]!=0:
                arr[left],arr[right]=arr[right],arr[left]
                left-=1
        return arr
arr=[7,8,0,6,0,0,5]
obj=Solution()
print(obj.MoveBeginning(arr))
