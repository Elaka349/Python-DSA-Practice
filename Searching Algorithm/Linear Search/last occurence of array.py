class Solution:
    def search(self,arr,target):
        for i in range(len(arr)-1,-1,-1):
            if arr[i]==target:
                return i
        return -1
obj=Solution()
print(obj.search([10,20,30,20,50],20,))

