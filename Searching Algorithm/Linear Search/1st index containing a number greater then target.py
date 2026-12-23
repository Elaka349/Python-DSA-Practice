class Solution:
    def search(self,arr,target):
        for i in range(len(arr)):
            if arr[i]>target:
                return i
        return -1
obj=Solution()
print(obj.search([2,4,6,8,10,12],6))
